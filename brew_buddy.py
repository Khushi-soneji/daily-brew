# brew_buddy.py: cheaper version. Sends only the top 3 relevant KB entries.
import glob, json, math, re, time
from baseline import call_llm, SYSTEM_PROMPT

TOP_K = 3  # how many KB entries we send to the LLM

# Words that carry no meaning for searching
STOPWORDS = {
    "a", "an", "the", "is", "are", "it", "of", "to", "in", "on", "for", "and", "or",
    "do", "does", "you", "your", "i", "my", "me", "we", "can", "how", "what", "who",
    "after", "have", "has", "hasn", "t", "s", "this", "that", "with", "be", "will",
    "ek", "mein", "hota", "hai", "ka", "ki", "ke", "kya", "hoga", "hain", "kitne",
}

# Extra English words to add when the question has these words.
# This also covers Hinglish, e.g. "din" means "days".
HINTS = {
    "din": ["days"],
    "chalega": ["last", "storage", "fresh"],
    "kitna": ["much"],
    "last": ["storage", "fresh"],
    "long": ["days"],
    "price": ["rs", "mrp"],
    "cost": ["rs", "price"],
    "discount": ["code", "off"],
    "coupon": ["code", "off"],
    "money": ["refund"],
    "arrived": ["delivery", "ship"],
    "late": ["delivery"],
    "delivered": ["delivery"],
}

# If the question has any of these, always include the medical safety entry
MEDICAL_WORDS = {
    "pregnant", "pregnancy", "heart", "medicine", "medication", "doctor",
    "diabetes", "bp", "blood", "pressure", "tablet", "tablets", "breastfeeding",
}


def stem(word):
    """Very simple stemming: cut common endings, keep the first 5 letters.
    So 'opened', 'opening', 'open' all become 'open'."""
    for ending in ("ing", "ed", "es", "s"):
        if word.endswith(ending) and len(word) > len(ending) + 2:
            word = word[: -len(ending)]
            break
    return word[:5]


def tokenize(text, add_hints=False):
    """Turns text into a list of searchable words."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    tokens = []
    for w in words:
        if w in STOPWORDS:
            continue
        tokens.append(stem(w))
        if add_hints:
            for extra in HINTS.get(w, []):
                tokens.append(stem(extra))
    return tokens


def load_entries():
    """Reads every file in /kb into a small dictionary."""
    entries = []
    for path in sorted(glob.glob("kb/*.txt")):
        raw = open(path, encoding="utf-8").read()
        entry_id = re.search(r"id: (\S+)", raw).group(1)
        entries.append({
            "id": entry_id,
            "raw": raw,
            "tokens": set(tokenize(raw)),  # includes the topic line too
        })
    return entries


ENTRIES = load_entries()


def make_idf(entries):
    """Rare words are worth more than common words (like 'coffee')."""
    idf = {}
    total = len(entries)
    all_tokens = set()
    for e in entries:
        all_tokens |= e["tokens"]
    for token in all_tokens:
        count = sum(1 for e in entries if token in e["tokens"])
        idf[token] = math.log((total + 1) / (count + 1)) + 1
    return idf


IDF = make_idf(ENTRIES)


def retrieve(question):
    """Returns the best KB entries for the question."""
    query = set(tokenize(question, add_hints=True))

    scored = []
    for e in ENTRIES:
        score = sum(IDF[t] for t in query if t in e["tokens"])
        if score > 0:
            scored.append((score, e))
    scored.sort(key=lambda pair: pair[0], reverse=True)
    best = [e for score, e in scored[:TOP_K]]

    # Safety rule: medical questions always get the doctor-advice entry first
    question_words = set(re.findall(r"[a-z]+", question.lower()))
    if question_words & MEDICAL_WORDS:
        safety = next(e for e in ENTRIES if e["id"] == "kb-003")
        best = [safety] + [e for e in best if e["id"] != "kb-003"]
        best = best[:TOP_K]

    # Nothing matched at all (e.g. off-topic): send only the support entry
    if not best:
        best = [e for e in ENTRIES if e["id"] == "kb-017"]

    return best


def answer(question):
    start = time.time()
    entries = retrieve(question)
    kb_text = "\n".join(e["raw"] for e in entries)
    text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb_text), question)
    return {
        "question": question,
        "answer": text,
        "kb_used": [e["id"] for e in entries],
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(time.time() - start, 2),
    }


if __name__ == "__main__":
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") if q.strip()]
    results = []
    for q in questions:
        r = answer(q)
        results.append(r)
        print(r["kb_used"], "<-", q)
        time.sleep(3)  # stay inside the free-tier rate limit
    json.dump(results, open("results_mine.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("done:", len(results), "questions")