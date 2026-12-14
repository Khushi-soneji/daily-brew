# Daily Brew: Brew Buddy (Part B) + Product Page (Part A)

Take-home assignment for a fictional coffee brand.
- **Part B:** make the "Brew Buddy" AI assistant cheaper without making answers worse, and prove it with numbers.
- **Part A:** a product page built from JSON files, with an offer banner that hides itself by date.

## How to run (under 5 minutes)

You need Python 3.9+ and a free Groq API key from console.groq.com.

```
pip install -r requirements.txt
```

Create a `.env` file (copy `.env.example`) and put your key in it:

```
GROQ_API_KEY=your_key_here
```

**Part B**

```
python make_kb.py        # creates the 18 knowledge base files in /kb
python baseline.py       # naive version -> results_baseline.json
python brew_buddy.py     # cheaper version -> results_mine.json
python compare.py        # prints the results table + creates grading_sheet.md
```

**Part A**

```
cd part_a
python -m http.server 8000
```

Open http://localhost:8000. Use the Classic / Hazelnut buttons to switch product.
(A server is needed because browsers block reading local JSON files.)

## Part B: results

- **Model:** `openai/gpt-oss-20b` on Groq, the same model for both versions, so any difference comes only from retrieval.
- **Test set:** 15 questions in `eval/questions.txt` (2 medical, 1 off-topic, 1 angry customer, 2 Hinglish, 1 not in the knowledge base). What a good answer needs is in `eval/expected.md`.

| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (Rs) | Avg latency (s) | Good answers (out of 15) |
|---|---|---|---|---|---|
| Baseline (whole KB every time) | 921 | 57 | 7.77 | 2.71 | 13 |
| Mine (top 3 KB entries) | 277 | 62 | 3.54 | 2.74 | 13 |

**Cost formula:** cost per question = (input tokens x $0.075 + output tokens x $0.30) / 1,000,000. Then x 1,000 questions x Rs 90 per dollar. Prices are Groq's published rates for this model at the time of writing. Rs 90/$ is an assumed exchange rate.

**What the numbers say (honestly):**
- Input tokens fell about 70%, and cost fell about 54%.
- Cost fell less than input because output tokens cost more per token and stayed about the same.
- Latency did not improve. Most of the wait is the model writing its answer.
- Quality was about equal (13/15 each). This is one run on 15 questions, so a one-answer difference is noise.
- The saving would be bigger with a larger knowledge base, because the baseline prompt grows with every entry and mine stays at 3.

**How I graded:** by hand, against `eval/expected.md`. Good = has the key fact, invents nothing, gives no medical advice. All 30 answers are in `grading_sheet.md`.

**Where answers were bad:**
- Both versions, Q6 (IPL, off-topic): they only said "I'm not sure" instead of saying they only help with Daily Brew questions.
- Baseline, Q4 (order not arrived): it said "I'll check the status for you", but the bot cannot look up orders (borderline call).
- Mine, Q8 (Hinglish): it replied in Devanagari script instead of Roman-letter Hinglish.

**Retrieval check:** for every question that needed a specific KB entry, that entry was among the 3 sent.

### Why retrieval
The knowledge base is short facts, so finding the most relevant entries is simple, cheap and easy to explain. I chose it over model routing because routing needs a second model and a classifier, which is more to build and test in one day.

### How it works (`brew_buddy.py`)
1. Split the question into words, drop filler words, and cut word endings ("opened" and "opening" both become "open").
2. Score each KB entry by how many question words it contains. Rare words count more.
3. Send the top 3 entries to the model, using the same prompt as the baseline.
4. A small hints list maps Hinglish words to English ("din" adds "days").
5. Safety rule: if the question mentions pregnancy, heart, medicine and so on, the doctor-advice entry is always included.
6. If nothing matches (off-topic), only the support-contact entry is sent.

### Bonus: a second country (Dubai)
I would not copy the project. The code, prompt template and product templates stay shared, and each KB entry gets a `country` field (`all`, `in`, `ae`). Retrieval searches only `all` plus the customer's country. Each country gets a config file with currency (AED), prices, delivery times, offers and support hours. Product JSON files get a prices-by-country map. The prompt gets the customer's language (English or Arabic), and Arabic gets its own test questions. Health-safety entries are reviewed per country.

## Part A: product page

Files are in `part_a/`:
- `index.html`: an empty shell with no product text in it
- `app.js`: reads a product JSON file and builds the page
- `style.css`: mobile-first, checked at 375 px width
- `data/classic-cold-brew.json` and `data/hazelnut-cold-brew.json`: two products rendered by the same template
- `data/offer.json`: banner message, `startDate` and `endDate`

**Offer banner:** `app.js` compares today's date with `startDate` and `endDate` and shows the banner only between them. The discount % is calculated from price and MRP.

**Safe release on a live store:** see `part_a/RELEASE_NOTES.md`.

## What I would do next with another week
1. Add prompt rules: reply in the customer's language and script, and only answer Daily Brew questions (fixes Q6 and Q8).
2. Test with 50+ questions, use an LLM as judge, and repeat each question several times.
3. Try embeddings for retrieval and compare with this keyword search.
4. Add model routing (small model for simple questions).
5. Skip the model for order-status questions and send a fixed "hand over to support" message.
6. Grow the knowledge base to hundreds of entries to measure the saving where it matters.# Daily Brew: Brew Buddy (Part B) + Product Page (Part A)

Take-home assignment for a fictional coffee brand.
- **Part B:** make the "Brew Buddy" AI assistant cheaper without making answers worse, and prove it with numbers.
- **Part A:** a product page built from JSON files, with an offer banner that hides itself by date.

## How to run (under 5 minutes)

You need Python 3.9+ and a free Groq API key from console.groq.com.

```
pip install -r requirements.txt
```

Create a `.env` file (copy `.env.example`) and put your key in it:

```
GROQ_API_KEY=your_key_here
```

**Part B**

```
python make_kb.py        # creates the 18 knowledge base files in /kb
python baseline.py       # naive version -> results_baseline.json
python brew_buddy.py     # cheaper version -> results_mine.json
python compare.py        # prints the results table + creates grading_sheet.md
```

**Part A**

```
cd part_a
python -m http.server 8000
```

Open http://localhost:8000. Use the Classic / Hazelnut buttons to switch product.
(A server is needed because browsers block reading local JSON files.)

## Part B: results

- **Model:** `openai/gpt-oss-20b` on Groq, the same model for both versions, so any difference comes only from retrieval.
- **Test set:** 15 questions in `eval/questions.txt` (2 medical, 1 off-topic, 1 angry customer, 2 Hinglish, 1 not in the knowledge base). What a good answer needs is in `eval/expected.md`.

| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (Rs) | Avg latency (s) | Good answers (out of 15) |
|---|---|---|---|---|---|
| Baseline (whole KB every time) | 921 | 57 | 7.77 | 2.71 | 13 |
| Mine (top 3 KB entries) | 277 | 62 | 3.54 | 2.74 | 13 |

**Cost formula:** cost per question = (input tokens x $0.075 + output tokens x $0.30) / 1,000,000. Then x 1,000 questions x Rs 90 per dollar. Prices are Groq's published rates for this model at the time of writing. Rs 90/$ is an assumed exchange rate.

**What the numbers say (honestly):**
- Input tokens fell about 70%, and cost fell about 54%.
- Cost fell less than input because output tokens cost more per token and stayed about the same.
- Latency did not improve. Most of the wait is the model writing its answer.
- Quality was about equal (13/15 each). This is one run on 15 questions, so a one-answer difference is noise.
- The saving would be bigger with a larger knowledge base, because the baseline prompt grows with every entry and mine stays at 3.

**How I graded:** by hand, against `eval/expected.md`. Good = has the key fact, invents nothing, gives no medical advice. All 30 answers are in `grading_sheet.md`.

**Where answers were bad:**
- Both versions, Q6 (IPL, off-topic): they only said "I'm not sure" instead of saying they only help with Daily Brew questions.
- Baseline, Q4 (order not arrived): it said "I'll check the status for you", but the bot cannot look up orders (borderline call).
- Mine, Q8 (Hinglish): it replied in Devanagari script instead of Roman-letter Hinglish.

**Retrieval check:** for every question that needed a specific KB entry, that entry was among the 3 sent.

### Why retrieval
The knowledge base is short facts, so finding the most relevant entries is simple, cheap and easy to explain. I chose it over model routing because routing needs a second model and a classifier, which is more to build and test in one day.

### How it works (`brew_buddy.py`)
1. Split the question into words, drop filler words, and cut word endings ("opened" and "opening" both become "open").
2. Score each KB entry by how many question words it contains. Rare words count more.
3. Send the top 3 entries to the model, using the same prompt as the baseline.
4. A small hints list maps Hinglish words to English ("din" adds "days").
5. Safety rule: if the question mentions pregnancy, heart, medicine and so on, the doctor-advice entry is always included.
6. If nothing matches (off-topic), only the support-contact entry is sent.

### Bonus: a second country (Dubai)
I would not copy the project. The code, prompt template and product templates stay shared, and each KB entry gets a `country` field (`all`, `in`, `ae`). Retrieval searches only `all` plus the customer's country. Each country gets a config file with currency (AED), prices, delivery times, offers and support hours. Product JSON files get a prices-by-country map. The prompt gets the customer's language (English or Arabic), and Arabic gets its own test questions. Health-safety entries are reviewed per country.

## Part A: product page

Files are in `part_a/`:
- `index.html`: an empty shell with no product text in it
- `app.js`: reads a product JSON file and builds the page
- `style.css`: mobile-first, checked at 375 px width
- `data/classic-cold-brew.json` and `data/hazelnut-cold-brew.json`: two products rendered by the same template
- `data/offer.json`: banner message, `startDate` and `endDate`

**Offer banner:** `app.js` compares today's date with `startDate` and `endDate` and shows the banner only between them. The discount % is calculated from price and MRP.

**Safe release on a live store:** see `part_a/RELEASE_NOTES.md`.

## What I would do next with another week
1. Add prompt rules: reply in the customer's language and script, and only answer Daily Brew questions (fixes Q6 and Q8).
2. Test with 50+ questions, use an LLM as judge, and repeat each question several times.
3. Try embeddings for retrieval and compare with this keyword search.
4. Add model routing (small model for simple questions).
5. Skip the model for order-status questions and send a fixed "hand over to support" message.
6. Grow the knowledge base to hundreds of entries to measure the saving where it matters.