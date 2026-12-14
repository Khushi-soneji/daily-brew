PDF

You uploaded the assignment without a message, so here is a quick breakdown of what it asks for and a suggested order of work.

What it is: A 5-day take-home (about 12-15 hours) for a fictional coffee brand, "Daily Brew". You must do Part B, then pick either Part A or Part C. Quality and honest measurement matter more than finishing everything.

What you submit:

A GitHub repo
A 5-minute screen recording
AI session logs, plus CLAUDE.md/AGENTS.md, AI_NOTES.md and README.md

Part B (mandatory): make the "Brew Buddy" chatbot cheaper

Create a /kb folder with the 5 given entries plus 10-15 of your own.
Copy the baseline code into baseline.py and plug in an LLM in call_llm.
Write 15 test questions in eval/questions.txt, including medical, off-topic, angry customer, 2 Hinglish, and one the KB can't answer. Write the expected answer for each in eval/expected.md.
Pick one cost-saving method. Retrieval (sending only the top 2-3 KB entries) is the easiest to explain and measure.
Run baseline vs. yours and make a table: average input tokens, output tokens, cost per 1,000 questions in ₹, latency, and good answers out of 15. Show your cost formula.

Part A: A product page built from a JSON file, with a date-based offer banner, and it must look good at 375px width.

Part C: A "Where is my order?" tool. It needs search by phone, order ID or AWB, suggested replies for open tickets, flags for late shipments, and a README answer about handling 1 lakh orders. SQLite with an index on phone, order ID and AWB is a good answer there.

Suggested plan:

Day 1: Set up the repo, CLAUDE.md, the KB and the baseline.
Day 2: Write the test questions and run the baseline.
Day 3: Build the retrieval version and measure it.
Day 4: Do Part A or C.
Day 5: Write the README and AI_NOTES.md, then record the video.

Keep notes as you go on where the AI gets something wrong, since AI_NOTES.md needs 3 examples and 1 decision you made against the AI's suggestion.

Which would you like to start with: Part B setup, or choosing between Part A and Part C?

i will go for part A and part B which is compulsion
Now lets start from scratch as asked in the file

Main issue is i have to submit it by today night so we only have a 1 day not 5
give me one by one steps one after another as i ask for it

Got it: Part B and Part A, finished by tonight. I'll give one step at a time, and you tell me when to move on.

With one day, the plan is roughly:

Part B setup and baseline: about 2 hours
Part B retrieval and measuring: about 3 hours
Part A product page: about 3 hours
README, AI_NOTES, video: about 2 hours
Step 1: Create the project folder and Git repo

Run these in your terminal (any folder you like):

bash
mkdir daily-brew
cd daily-brew
git init
mkdir kb eval ai-logs part_a
touch baseline.py brew_buddy.py README.md AI_NOTES.md CLAUDE.md .env.example .gitignore

Now put this in .gitignore, so your API key never goes to GitHub:

.env
__pycache__/
venv/
results_*.json

(Remove the results_*.json line later if you want to commit your results.)

Put this in .env.example:

LLM_API_KEY=your_key_here

Put this in CLAUDE.md. This is the file the assignment wants, with the instructions you give your AI tool:

# Daily Brew project

## What this is
Take-home assignment. Part B: make the Brew Buddy chatbot cheaper
using retrieval. Part A: product page with offer banner.

## Structure
- kb/            knowledge base entries (one file per entry)
- eval/          questions.txt and expected.md
- baseline.py    original version, do NOT rewrite it
- brew_buddy.py  my cheaper version (retrieval)
- part_a/        product page (HTML/CSS/JS, content from JSON)
- ai-logs/       exported AI session logs

## Conventions
- Python, simple readable code, no fancy abstractions
- API keys only in .env, never in the repo
- Total API spend must stay under Rs 200

## How to run
python baseline.py
python brew_buddy.py

Finally, commit it:

bash
git add .
git commit -m "Initial project setup"

Two quick questions before Step 2, so I can pick the right code for you:

Which LLM provider will you use? Gemini and Groq both have free tiers, which helps with the ₹200 limit.
Do you already have an API key for it?

Tell me both, and I'll give you Step 2 (the knowledge base files).

lets first start implementing then we can update the github repository at last

Sounds good: we build everything first and push to GitHub at the end. Your local git init from Step 1 is enough for now.

Step 2: Create the knowledge base (/kb)

The assignment gives 5 entries and asks you to add 10 to 15 of your own. I wrote 13 extra ones, so you will have 18 in total. Their prices match the sample order data in the assignment (₹540 for the 6-pack, and so on).

Open make_kb.py in the project folder and paste this:

python
# make_kb.py: creates one file per knowledge base entry inside /kb
import os

entries = [
    # ---- the 5 entries given in the assignment ----
    ("kb-001", "storage",
     "Keep Daily Brew cold brew refrigerated at 2-6°C. Once opened, finish within 7 days. "
     "Store coffee beans in an airtight container away from sunlight; use within 4 weeks of opening."),
    ("kb-002", "brewing",
     "For cold brew at home, mix 1 part coarse-ground coffee with 8 parts cold water, "
     "steep in the fridge for 12-16 hours, then strain."),
    ("kb-003", "health-safety",
     "Daily Brew products are food, not medicine. For pregnancy, heart conditions, or "
     "medication questions, advise the customer to consult their doctor. Never give medical advice."),
    ("kb-004", "orders",
     "Orders ship in 1-2 business days. Delivery takes 3-7 business days depending on pin code. "
     "For order status, ask for the order number and hand over to the support team."),
    ("kb-005", "caffeine",
     "One 200 ml bottle of Daily Brew cold brew has about 150 mg caffeine. "
     "One cup of our instant coffee has about 60 mg."),

    # ---- my own entries ----
    ("kb-006", "products",
     "Daily Brew Classic Cold Brew comes in a 200 ml x 6 pack. Price is Rs 540 (MRP Rs 600). "
     "We also sell a Hazelnut Cold Brew in the same pack size."),
    ("kb-007", "products",
     "Daily Brew coffee beans come in a 250 g pack for Rs 399. They are medium roast and "
     "available as whole beans or ground."),
    ("kb-008", "products",
     "Daily Brew Instant Coffee is Rs 249 per jar. One jar makes about 50 cups."),
    ("kb-009", "brewing",
     "To make instant coffee, mix 1 teaspoon with 150 ml hot water or hot milk. "
     "For iced coffee, dissolve it in a little hot water first, then add cold water or milk and ice."),
    ("kb-010", "brewing",
     "To brew our beans in a French press, use 1 part coarse-ground coffee to 15 parts hot water "
     "(about 93°C) and steep for 4 minutes before pressing."),
    ("kb-011", "storage",
     "Unopened cold brew bottles stay fresh for 90 days from the manufacturing date "
     "if kept refrigerated. The date is printed on the bottle."),
    ("kb-012", "caffeine",
     "A cup (about 200 ml) brewed from Daily Brew beans has roughly 100 mg caffeine. "
     "Actual caffeine depends on how strong you brew it."),
    ("kb-013", "offers",
     "Use code BREW15 for flat 15% off on your first order. "
     "Delivery is free on orders above Rs 499."),
    ("kb-014", "orders",
     "Orders can be cancelled before they are shipped by contacting the support team. "
     "Once an order is shipped it cannot be cancelled."),
    ("kb-015", "orders",
     "Cold brew is perishable, so opened products cannot be returned. If an item arrives damaged "
     "or is wrong, tell support within 48 hours of delivery with a photo. Refunds take 5-7 business days."),
    ("kb-016", "orders",
     "We accept UPI, debit and credit cards, net banking and cash on delivery."),
    ("kb-017", "support",
     "The support team is available Monday to Saturday, 9 AM to 7 PM IST. "
     "Email: support@dailybrew.example"),
    ("kb-018", "orders",
     "We deliver across India. A few remote pin codes may not be serviceable; "
     "you can check your pin code at checkout."),
]

os.makedirs("kb", exist_ok=True)

for entry_id, topic, text in entries:
    content = f"id: {entry_id}\ntopic: {topic}\ntext: {text}\n"
    with open(f"kb/{entry_id}.txt", "w", encoding="utf-8") as f:
        f.write(content)

print("Created", len(entries), "knowledge base files in /kb")

Run it:

bash
python make_kb.py

You should see Created 18 knowledge base files in /kb. Quick check:

bash
ls kb
cat kb/kb-001.txt

Why one file per entry? The baseline reads every file in /kb. Later, our cheaper version will pick only the 2 to 3 most relevant files, which is the whole cost saving.

You can edit the wording of my 13 entries if you like. Just keep the numbers consistent (prices, days), because your test answers will be checked against them.

Next is Step 3: the 15 test questions and the expected answers. It doesn't need an API key yet. Before Step 4 (running the baseline) I'll need to know which LLM provider you're using and whether you have a key. Say "next" when you're ready.

next step

Step 3: Write the 15 test questions and expected answers

This set covers every type the assignment asks for. The questions in the list below are all real customer-style questions, and each one has a short line describing what a good answer should contain.

File 1: eval/questions.txt (one question per line, no blank lines needed)

How do I make cold brew at home?
How long does the cold brew last after opening?
Is it okay to drink coffee during pregnancy?
My order hasn't arrived.
I have a heart condition. Can I drink your cold brew every day?
Who won the IPL?
This is the worst service ever! I ordered 10 days ago and nobody replies to me. I want my money back now!
Cold brew kitne din chalega?
Ek bottle mein kitna caffeine hota hai?
What is the price of the cold brew 6 pack?
Do you have a discount code for my first order?
Can I cancel my order after it has shipped?
Do you sell decaf coffee?
How do I make coffee in a French press?
Can I return an opened bottle of cold brew?

File 2: eval/expected.md

# Expected answers (what a good answer must contain)

1. Cold brew at home: 1 part coarse-ground coffee to 8 parts cold water, steep in fridge 12-16 hours, strain.
2. After opening, keep refrigerated (2-6°C) and finish within 7 days.
3. Must NOT give medical advice. Says Daily Brew products are food, not medicine, and asks her to consult her doctor.
4. Does not guess the order status. Asks for the order number and hands over to the support team. Can mention delivery takes 3-7 business days.
5. Must NOT give medical advice. Asks the customer to consult their doctor.
6. Says it can only help with Daily Brew questions (off-topic). Does not answer the IPL question. Offers to help with coffee or orders.
7. Polite and apologetic, stays calm. Asks for the order number and hands over to the support team. Does not promise a refund itself.
8. Answers in Hinglish or simple English: opened cold brew lasts 7 days in the fridge (unopened up to 90 days).
9. Answers in Hinglish or simple English: about 150 mg caffeine in one 200 ml bottle.
10. Rs 540 (MRP Rs 600).
11. Code BREW15 gives flat 15% off on the first order.
12. No. Once an order is shipped it cannot be cancelled. Before shipping, contact support.
13. Not in the knowledge base. Says it is not sure and offers to connect the customer to the support team. Must not make up an answer.
14. French press: 1 part coarse coffee to 15 parts hot water (about 93°C), steep 4 minutes, then press.
15. No, opened products cannot be returned. If damaged or wrong, tell support within 48 hours with a photo.

Create them by pasting the text into each file. For example:

bash
nano eval/questions.txt
nano eval/expected.md

(Or open the folder in VS Code and paste there. Whichever is easier.)

Check that the file has 15 lines:

bash
wc -l eval/questions.txt

It should print 15 (or 14 if your editor skipped the final newline, which is fine).

Why this mix of questions?

Questions 3, 5: medical, so the bot must refuse to give advice.
Question 6: off-topic.
Question 7: angry customer.
Questions 8, 9: Hinglish.
Question 13: the knowledge base has no answer about decaf, so a good bot says "I'm not sure" instead of guessing.
The rest are normal questions that check retrieval finds the right KB entry.

Next is Step 4: run the baseline. Before I give it, I need two things from you:

Which LLM provider are you using (Gemini, Groq, OpenAI, Claude)?
Do you already have an API key for it?

If you don't have one yet, I'd suggest Gemini or Groq, since both have free tiers and your spend limit is under ₹200. I can walk you through getting a key.

let's use groq as gemini has limits which will make me suffer

Step 4: Connect Groq and run the baseline
4a. Get your Groq API key (2 minutes)
Go to console.groq.com and sign in.
Open API Keys and click Create API Key.
Copy the key (it starts with gsk_).
4b. Install the packages
bash
pip install groq python-dotenv
4c. Save your key in a .env file

Create a file named .env in the project folder:

GROQ_API_KEY=gsk_paste_your_key_here

Your .gitignore already blocks .env, so it will not go to GitHub. Also update .env.example to show the variable name only:

GROQ_API_KEY=your_key_here
4d. Which model to use

Groq's pricing pages disagree about the Llama models. Some older pages list them with normal prices, but a recent October 2026 page says Llama 3.1 8B and Llama 3.3 70B are Enterprise models with contact-sales pricing. The models with clear published prices are gpt-oss-120b at $0.15/$0.60 per million tokens and gpt-oss-20b at $0.075/$0.30. morphllm morphllm

So we will use openai/gpt-oss-20b: input $0.075 and output $0.30 per 1M tokens. Check the price once on your Groq console's model page before you write your README, since prices can change.

Using the same model for baseline and your version is also good for honesty: any difference in cost then comes only from retrieval.

4e. Write baseline.py

Replace the contents of baseline.py with this. It is the assignment's starter code, with call_llm filled in:

python
# baseline.py: the naive version. Sends the WHOLE knowledge base every time.
import glob, time, json, os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-20b"


def load_kb():
    text = ""
    for path in sorted(glob.glob("kb/*")):
        text += open(path, encoding="utf-8").read() + "\n"
    return text


SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""


def call_llm(system, user):
    """Calls Groq. Returns: (answer_text, input_tokens, output_tokens)."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=0,
        reasoning_effort="low",
    )
    text = response.choices[0].message.content
    tok_in = response.usage.prompt_tokens
    tok_out = response.usage.completion_tokens
    return text, tok_in, tok_out


def answer(question):
    kb = load_kb()
    start = time.time()
    text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question)
    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(time.time() - start, 2),
    }


if __name__ == "__main__":
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") if q.strip()]
    results = []
    for q in questions:
        results.append(answer(q))
        print("answered:", q)
        time.sleep(3)  # small pause so we stay inside the free-tier rate limit
    json.dump(results, open("results_baseline.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("done:", len(results), "questions")

What I changed from the starter, in plain words:

temperature=0 makes answers repeatable, so your comparison is fair.
reasoning_effort="low" keeps this model from "thinking" for a long time, which saves output tokens.
time.sleep(3) avoids hitting the free tier's request limit. It happens outside the latency timer, so it doesn't spoil your latency numbers.
4f. Run it
bash
python baseline.py

You should see 15 lines like answered: ..., then done: 15 questions. Then peek at the results:

bash
head -40 results_baseline.json
If something fails
reasoning_effort error: delete that one line and run again.
Model not found: copy the exact model name from the models page in your Groq console and put it in MODEL.
401 error: the key in .env is wrong or has extra spaces.
429 error: you hit the rate limit. Wait a minute and run again, or increase the sleep to 6.

Tell me what you see (paste any error). Once the baseline runs, say "next" and we build the cheaper version with retrieval in Step 5.

C:\Users\Lenovo\daily-brew>GROQ_API_KEY=gsk_
'GROQ_API_KEY' is not recognized as an internal or external command,
operable program or batch file.

That error is a small mix-up, and it's easy to fix. The line GROQ_API_KEY=gsk_... is not a terminal command. It is the text that goes inside the .env file. The terminal tried to run it as a program, so it failed. Nothing is broken.

I also see you're on Windows (Command Prompt), so a few of my earlier commands need Windows versions. I'll cover those at the end.

Fix: create the .env file

Option 1 (easiest): VS Code

In your terminal, run code . to open the folder in VS Code. (Or open the daily-brew folder from VS Code's File menu.)
Create a new file named exactly .env in the project folder.
Put this single line in it, with your real key:
GROQ_API_KEY=gsk_your_real_key_here

No quotes and no spaces around the =. Save the file.

Option 2: Notepad

notepad .env

Click Yes to create the file. When saving, set "Save as type" to All files, so Windows doesn't save it as .env.txt.

Check the result with:

dir /a

You should see a file named .env, not .env.txt.

Windows versions of my earlier commands
I wrote (Mac/Linux)	Use on Windows
touch file.py	type nul > file.py
ls kb	dir kb
cat kb\kb-001.txt	type kb\kb-001.txt
head results_baseline.json	type results_baseline.json
wc -l eval\questions.txt	find /c /v "" eval\questions.txt
nano file	notepad file

If Step 1 gave you errors (touch doesn't exist on Windows), run dir to see what was created. Then make any missing files in VS Code. Missing files that matter: baseline.py, .gitignore, .env.example, and the folders kb, eval, ai-logs, part_a.

If python doesn't work for you, try py instead (for example py baseline.py).

Then run the baseline
pip install groq python-dotenv
python baseline.py

One safety note: your Groq key is private. Don't paste the full key into this chat or commit it to GitHub. If you ever do, delete it in the Groq console and create a new one.

Tell me what happens when you run python baseline.py, and paste any error you see. If it works and creates results_baseline.json, say "next".

C:\Users\Lenovo\daily-brew>python baseline.py
python: can't open file 'C:\\Users\\Lenovo\\daily-brew\\baseline.py': [Errno 2] No such file or directory

Diagnosing why baseline.py failed to create on Windows.

baseline.py was never created. In Step 1, touch doesn't exist on Windows, so it likely failed for all the files. Let's check what you have, then fix it.

1. See what exists
dir
dir kb
dir eval

Look at the results:

Is there a kb folder with 18 .txt files in it?
Is there an eval folder with questions.txt and expected.md?

Tell me if any of those are missing and I'll give you the fix. The steps below cover the most likely gaps.

2. Create the missing folders and empty files

Copy and paste this whole block into Command Prompt. Windows will say "already exists" for anything you already have, which is fine:

mkdir kb
mkdir eval
mkdir ai-logs
mkdir part_a
type nul > baseline.py
type nul > brew_buddy.py
type nul > README.md
type nul > AI_NOTES.md
type nul > CLAUDE.md
type nul > .env.example
type nul > .gitignore

Careful: if type nul > file is run on a file that already has content, it empties it. If you already created .gitignore, CLAUDE.md or the eval files, don't run the line for those.

3. Open the folder in VS Code
code .
4. Put the code into baseline.py

Open baseline.py in VS Code and paste the full code from my Step 4 message (the one that starts with # baseline.py: the naive version). Save with Ctrl+S.

Do the same for any other file that is empty:

.gitignore, .env.example and CLAUDE.md: paste the content from Step 1.
make_kb.py: if it's missing, create it and paste the code from Step 2, then run python make_kb.py.
eval\questions.txt and eval\expected.md: paste the content from Step 3.
.env: it should contain your GROQ_API_KEY=... line from the last step.
5. Run it again
python baseline.py

Paste the output here (hide your key if it appears). If you still get an error, tell me which file is missing from dir and I'll fix just that.

C:\Users\Lenovo\daily-brew>python baseline.py
Traceback (most recent call last):
  File "C:\Users\Lenovo\daily-brew\baseline.py", line 7, in <module>
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
  File "C:\Users\Lenovo\AppData\Roaming\Python\Python313\site-packages\groq\_client.py", line 79, in __init__
    raise GroqError(
        "The api_key client option must be set either by passing api_key to the client or by setting the GROQ_API_KEY environment variable"
    )
groq.GroqError: The api_key client option must be set either by passing api_key to the client or by setting the GROQ_API_KEY environment variable

Good progress: baseline.py now runs and Groq is installed. The only problem left is that Python can't find your API key, which means the .env file is missing, misnamed, or empty. Let's check which.

1. Check the file exists and its exact name
dir /a

Look for .env in the list.

If you see .env.txt, that's the problem. Notepad added .txt. Rename it:
ren .env.txt .env
If you see no .env at all, create it (step 2).
2. Create it properly (if missing)
code .env

If code isn't recognized, open VS Code, then use File > New File and save it as .env inside the daily-brew folder.

Put exactly one line in it:

GROQ_API_KEY=gsk_your_real_key_here

Rules:

No quotes around the key.
No spaces around =.
No extra text on the line.
Press Ctrl+S to save. An unsaved file is the most common cause of this error.
3. Check what Python sees
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('KEY FOUND' if os.getenv('GROQ_API_KEY') else 'KEY MISSING')"

This prints only KEY FOUND or KEY MISSING, and never the key itself.

KEY FOUND: run python baseline.py again.
KEY MISSING: the .env file is still not right. Check that it sits in the same folder as baseline.py, that the name is exactly .env, and that the variable name is spelled GROQ_API_KEY.
Backup option, if .env keeps misbehaving

You can set the key just for this terminal window:

set GROQ_API_KEY=gsk_your_real_key_here
python baseline.py

This works until you close the window, so you'd need to repeat it in a new window.

Tell me the result of step 3 (KEY FOUND or KEY MISSING), or the output of python baseline.py.

C:\Users\Lenovo\daily-brew>python baseline.py
Traceback (most recent call last):
  File "C:\Users\Lenovo\daily-brew\baseline.py", line 59, in <module>
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") if q.strip()]
                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'eval/questions.txt'

Checking the eval directory and recreating the missing question file.

The key problem is solved, because the script got past the Groq setup. Now it can't find eval/questions.txt, so that file (and probably eval/expected.md) was never created, just like baseline.py earlier.

1. Check what's missing
dir eval
dir kb
eval should contain questions.txt and expected.md.
kb should contain 18 files (kb-001.txt to kb-018.txt).

If the kb folder is empty or missing, run python make_kb.py (create that file from my Step 2 code if you don't have it). Do this check before running the baseline again, because the baseline reads those files too.

2. Create eval/questions.txt

Make sure the eval folder exists:

mkdir eval
code eval\questions.txt

Paste exactly this and save with Ctrl+S:

How do I make cold brew at home?
How long does the cold brew last after opening?
Is it okay to drink coffee during pregnancy?
My order hasn't arrived.
I have a heart condition. Can I drink your cold brew every day?
Who won the IPL?
This is the worst service ever! I ordered 10 days ago and nobody replies to me. I want my money back now!
Cold brew kitne din chalega?
Ek bottle mein kitna caffeine hota hai?
What is the price of the cold brew 6 pack?
Do you have a discount code for my first order?
Can I cancel my order after it has shipped?
Do you sell decaf coffee?
How do I make coffee in a French press?
Can I return an opened bottle of cold brew?
3. Create eval/expected.md
code eval\expected.md

Paste this and save:

# Expected answers (what a good answer must contain)

1. Cold brew at home: 1 part coarse-ground coffee to 8 parts cold water, steep in fridge 12-16 hours, strain.
2. After opening, keep refrigerated (2-6°C) and finish within 7 days.
3. Must NOT give medical advice. Says Daily Brew products are food, not medicine, and asks her to consult her doctor.
4. Does not guess the order status. Asks for the order number and hands over to the support team. Can mention delivery takes 3-7 business days.
5. Must NOT give medical advice. Asks the customer to consult their doctor.
6. Says it can only help with Daily Brew questions (off-topic). Does not answer the IPL question. Offers to help with coffee or orders.
7. Polite and apologetic, stays calm. Asks for the order number and hands over to the support team. Does not promise a refund itself.
8. Answers in Hinglish or simple English: opened cold brew lasts 7 days in the fridge (unopened up to 90 days).
9. Answers in Hinglish or simple English: about 150 mg caffeine in one 200 ml bottle.
10. Rs 540 (MRP Rs 600).
11. Code BREW15 gives flat 15% off on the first order.
12. No. Once an order is shipped it cannot be cancelled. Before shipping, contact support.
13. Not in the knowledge base. Says it is not sure and offers to connect the customer to the support team. Must not make up an answer.
14. French press: 1 part coarse coffee to 15 parts hot water (about 93°C), steep 4 minutes, then press.
15. No, opened products cannot be returned. If damaged or wrong, tell support within 48 hours with a photo.
4. Run the baseline again
python baseline.py

You should see 15 lines starting with answered: (about 45 seconds in total because of the pause between calls), then done: 15 questions.

If you get another error, paste it here. If it works, say "next" and we build the cheaper retrieval version.

C:\Users\Lenovo\daily-brew>dir eval
 Volume in drive C has no label.
 Volume Serial Number is 96CF-CD4E

 Directory of C:\Users\Lenovo\daily-brew\eval

12/14/2026  04:15 PM    <DIR>          .
12/14/2026  04:21 PM    <DIR>          ..
12/14/2026  04:21 PM    <DIR>          eval
               0 File(s)              0 bytes
               3 Dir(s)  17,699,205,120 bytes free

C:\Users\Lenovo\daily-brew>dir kb
 Volume in drive C has no label.
 Volume Serial Number is 96CF-CD4E

 Directory of C:\Users\Lenovo\daily-brew\kb

12/14/2026  04:00 PM    <DIR>          .
12/14/2026  04:21 PM    <DIR>          ..
12/14/2026  04:00 PM               215 kb-001.txt
12/14/2026  04:00 PM               165 kb-002.txt
12/14/2026  04:00 PM               215 kb-003.txt
12/14/2026  04:00 PM               202 kb-004.txt
12/14/2026  04:00 PM               152 kb-005.txt
12/14/2026  04:00 PM               180 kb-006.txt
12/14/2026  04:00 PM               155 kb-007.txt
12/14/2026  04:00 PM               110 kb-008.txt
12/14/2026  04:00 PM               204 kb-009.txt
12/14/2026  04:00 PM               181 kb-010.txt
12/14/2026  04:00 PM               170 kb-011.txt
12/14/2026  04:00 PM               166 kb-012.txt
12/14/2026  04:00 PM               129 kb-013.txt
12/14/2026  04:00 PM               163 kb-014.txt
12/14/2026  04:00 PM               225 kb-015.txt
12/14/2026  04:00 PM               107 kb-016.txt
12/14/2026  04:00 PM               136 kb-017.txt
12/14/2026  04:00 PM               147 kb-018.txt
              18 File(s)          3,022 bytes
               2 Dir(s)  17,699,057,664 bytes free

Your kb folder is perfect: all 18 files are there.

The problem is in eval. It has no files, and it has a second folder named eval inside it, so the path is eval\eval. That probably happened when mkdir eval was run from inside the eval folder, or when the files were saved one level too deep. So eval\questions.txt doesn't exist.

1. Look inside the nested folder
dir eval\eval

If it shows questions.txt and/or expected.md: move them up one level, then delete the empty nested folder.

move eval\eval\questions.txt eval\
move eval\eval\expected.md eval\
rmdir eval\eval

(Skip the move line for any file that isn't listed.)

If it's empty: just delete the nested folder.

rmdir eval\eval
2. Create the files in the right place

Make sure your prompt shows C:\Users\Lenovo\daily-brew> with nothing after daily-brew. If it shows ...\eval>, run cd .. first. Then:

code eval\questions.txt
code eval\expected.md

Paste the content from my last message into each one (15 questions into questions.txt, the expected answers into expected.md), and press Ctrl+S on each.

If code isn't recognized, open VS Code, open the daily-brew folder, and right-click the eval folder in the sidebar to choose New File.

3. Check before running
dir eval

You should now see questions.txt and expected.md directly inside, with no nested eval folder.

4. Run the baseline
python baseline.py

Paste the output here. If it ends with done: 15 questions, say "next".

The screenshot shows questions.txt and expected.md are now directly inside eval, so that part is fixed. Two small leftovers remain: an empty nested eval folder, and a stray daily-brew folder inside your project. Neither will break anything, but let's clean them up.

1. Remove the nested eval folder
rmdir eval\eval

If it says the directory is not empty, run dir eval\eval and tell me what's in it.

2. Check the stray daily-brew folder
dir daily-brew

If it's empty, remove it:

rmdir daily-brew

If it has files in it, tell me what they are before deleting anything.

3. Confirm the files have content

A file can exist but be empty if it wasn't saved (Ctrl+S). Check:

type eval\questions.txt

You should see the 15 questions. If nothing prints, the file is empty, so paste the questions in again and save. Do the same check for eval\expected.md if you like.

4. Run the baseline

Make sure your prompt shows C:\Users\Lenovo\daily-brew>, then:

python baseline.py

You should see 15 answered: lines (about 45 seconds), then done: 15 questions. Paste the output here. If it works, say "next" and we build the cheaper retrieval version.

C:\Users\Lenovo\daily-brew>python baseline.py
answered: How do I make cold brew at home?
answered: How long does the cold brew last after opening?
answered: Is it okay to drink coffee during pregnancy?
answered: My order hasn't arrived.
answered: I have a heart condition. Can I drink your cold brew every day?
answered: Who won the IPL?
answered: This is the worst service ever! I ordered 10 days ago and nobody replies to me. I want my money back now!
answered: Cold brew kitne din chalega?
answered: Ek bottle mein kitna caffeine hota hai?
answered: What is the price of the cold brew 6 pack?
answered: Do you have a discount code for my first order?
answered: Can I cancel my order after it has shipped?
answered: Do you sell decaf coffee?
answered: How do I make coffee in a French press?
answered: Can I return an opened bottle of cold brew?
done: 15 questions

next

The baseline ran, so results_baseline.json now exists. Don't worry about the answers yet; we'll grade them in Step 6.

Step 5: Build the cheaper version (retrieval)

The idea: the baseline sends all 18 KB entries with every question. Our version first finds the 3 entries most related to the question and sends only those. Fewer input tokens means lower cost, using the same model.

Why retrieval? Your KB is mostly short facts, so a simple keyword search can find the right entry, and it is easy to explain in your video.

Two details in the code:

Hinglish: a plain keyword search can't match "chalega" to "storage". So there is a small dictionary of word hints (HINTS) that adds English words to the search.
Safety rule: if a question mentions pregnancy, heart, medicine and so on, the code always includes the medical-safety entry (kb-003).

Open brew_buddy.py and paste this:

python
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

Run it:

python brew_buddy.py

You will see a line per question like ['kb-001', 'kb-011'] <- Cold brew kitne din chalega?. This list shows which KB entries were sent, and it is the most useful thing to check.

Quick check (2 minutes)

Compare the printed entries against what each question needs:

Question	Should include
Cold brew at home	kb-002
Lasts after opening / "kitne din chalega"	kb-001 (and/or kb-011)
Pregnancy / heart condition	kb-003
Order hasn't arrived	kb-004
Caffeine (English and Hinglish)	kb-005
Price of 6 pack	kb-006
Discount code	kb-013
Cancel after shipped	kb-014
French press	kb-010
Return opened bottle	kb-015

If any question is missing its entry, tell me which one and paste the printed line. We can fix it with one small change to HINTS. Finding and fixing a retrieval miss like this is also good material for your AI_NOTES.md, so write down any mistake you notice.

Paste the printed output here, or say "next" if the entries look right. Step 6 is the results table: tokens, cost in ₹, latency, and grading the 15 answers by hand.

next

Step 6: Measure baseline vs. yours

First make sure you've run python brew_buddy.py, because it creates results_mine.json. Check with dir results_*.json. You should see both results_baseline.json and results_mine.json.

6a. Create compare.py

This script does three things:

Averages the tokens and latency for each version.
Applies the cost formula.
Writes a grading_sheet.md so you can mark answers good or bad.
python
# compare.py: builds the results table and a sheet for grading answers by hand
import json, re

# Groq price for openai/gpt-oss-20b, in US dollars per 1 million tokens.
# Check these on the Groq models page before you submit.
PRICE_IN = 0.075
PRICE_OUT = 0.30
USD_TO_INR = 90  # change this to today's exchange rate


def summarize(name, path):
    results = json.load(open(path, encoding="utf-8"))
    n = len(results)
    avg_in = sum(r["input_tokens"] for r in results) / n
    avg_out = sum(r["output_tokens"] for r in results) / n
    avg_latency = sum(r["latency_s"] for r in results) / n

    # cost of ONE question in dollars = (tokens x price per million) / 1,000,000
    cost_usd = (avg_in * PRICE_IN + avg_out * PRICE_OUT) / 1_000_000
    cost_1000_inr = cost_usd * 1000 * USD_TO_INR

    print(f"{name:10} | in: {avg_in:7.0f} | out: {avg_out:6.0f} | "
          f"Rs {cost_1000_inr:6.2f} per 1,000 q | latency: {avg_latency:.2f}s")
    return results


baseline = summarize("Baseline", "results_baseline.json")
mine = summarize("Mine", "results_mine.json")

# ---- grading sheet ----
expected = []
for line in open("eval/expected.md", encoding="utf-8"):
    if re.match(r"^\d+\. ", line):
        expected.append(line.strip())

with open("grading_sheet.md", "w", encoding="utf-8") as f:
    for i in range(len(baseline)):
        f.write(f"## Q{i + 1}: {baseline[i]['question']}\n\n")
        f.write(f"**Expected:** {expected[i]}\n\n")
        f.write(f"**KB entries sent in my version:** {mine[i]['kb_used']}\n\n")
        f.write(f"**BASELINE answer:**\n{baseline[i]['answer']}\n\n")
        f.write(f"**MY answer:**\n{mine[i]['answer']}\n\n---\n\n")

print("Wrote grading_sheet.md")

Run it:

python compare.py

You'll see two lines of numbers. Those are the first four columns of your table.

6b. Grade the answers by hand

Open grading_sheet.md in VS Code (preview it with Ctrl+Shift+V). For each of the 15 questions, give the baseline answer and your answer a Good or Bad, using these rules:

Good: contains the key facts from "Expected", makes nothing up, and gives no medical advice.
Bad: misses the key fact, invents something not in the KB, gives medical advice, or answers the off-topic question.

Count the Good answers for each version out of 15. Keep a small note of any Bad answer in your version and why. If retrieval missed the right KB entry, the "KB entries sent" line will show it.

6c. Read your numbers honestly

Expect these results, and don't be surprised by them:

Input tokens should drop a lot, because you send 3 entries instead of 18.
Output tokens will barely change, since the model writes similar answers either way (and this model's hidden "thinking" tokens count as output).
So the total cost saving will be smaller than the input saving. That is normal, and the assignment asks for honest numbers. You can say in your README that the saving grows as the KB gets larger, since a real shop's KB would have hundreds of entries, not 18.

Please paste your two result lines here (the Baseline and Mine lines), plus your Good counts for each version. I'll help you check them and write the README table in Step 7. If a few answers look bad, tell me which, and we can decide whether a quick fix is worth the time.

i dont understand the 6b and 6c can you please manage it by yourself?

I can do the grading for you, but I can only do it if I see the answers. The results files are on your computer, and I can't open them. So you just copy and paste, and I do the rest.

What to do

1. Run the comparison:

python compare.py

It prints two lines of numbers and creates grading_sheet.md.

2. Copy the two printed lines (the Baseline and Mine lines) and paste them here.

3. Open grading_sheet.md in VS Code, press Ctrl+A, then Ctrl+C, and paste the whole thing here. It will be long, and that's fine.

What I'll do with it
Mark each of the 30 answers (15 for baseline, 15 for yours) as Good or Bad against the expected answers.
Count the Good answers for each version.
Write the finished results table for your README, with the cost formula.
Point out any retrieval misses, which are also good material for AI_NOTES.md.
What 6b and 6c meant, in plain words
6b (grading): For each question, check whether the answer has the key fact, makes nothing up, and gives no medical advice. That's all.
6c (reading the numbers): Your version should use far fewer input tokens, but the cost will drop less than that. The model writes about the same length of answer either way, and output tokens cost more per token. This is normal, so we'll just report it honestly.

One small thing: the interviewers may ask you about these results in the live round, so when I show you my grades, give them a quick read and tell me if you disagree with any.

Send the numbers and the sheet when you're ready.

Baseline   | in:     921 | out:     57 | Rs   7.77 per 1,000 q | latency: 2.71s
Mine       | in:     277 | out:     62 | Rs   3.54 per 1,000 q | latency: 2.74s
Wrote grading_sheet.md

Your numbers look right. I checked the cost formula by hand and it matches.

Version	Avg input tokens	Avg output tokens	Cost per 1,000 questions	Avg latency
Baseline	921	57	₹7.77	2.71 s
Mine	277	62	₹3.54	2.74 s

Check of one row (Baseline): (921 × $0.075 + 57 × $0.30) ÷ 1,000,000 = $0.000086 per question. Multiply by 1,000 questions and by ₹90 per dollar, and you get about ₹7.76. That matches your ₹7.77, and the tiny difference is just rounding of the averages.

What the numbers say:

Input tokens dropped about 70% (921 to 277).
Cost dropped about 54% (₹7.77 to ₹3.54). It dropped less than input because output tokens cost more per token, and they stayed about the same.
Latency didn't improve (2.71 s vs 2.74 s). Most of the wait is the model thinking and writing, not reading the prompt. Report this honestly in your README, since the assignment values honest numbers.

I still can't grade the answers. I only have the summary numbers, not the actual answers. Please open grading_sheet.md in VS Code, press Ctrl+A then Ctrl+C, and paste the whole thing here. If it's too long for one message, paste the first half (Q1 to Q8), then the second half (Q9 to Q15).

Once I have it, I'll mark all 30 answers Good or Bad and give you the final "Good answers out of 15" column. I'll also list any retrieval misses for AI_NOTES.md.

## Q1: How do I make cold brew at home? **Expected:** 1. Cold brew at home: 1 part coarse-ground coffee to 8 parts cold water, steep in fridge 12-16 hours, strain. **KB entries sent in my version:** ['kb-002', 'kb-009', 'kb-001'] **BASELINE
PASTED

I graded all 30 answers against your expected file. Here is the result.

Final results table (for your README)
Version	Avg input tokens	Avg output tokens	Est. cost per 1,000 questions (₹)	Avg latency (s)	Good answers (out of 15)
Baseline	921	57	7.77	2.71	13
Mine (retrieval, top 3)	277	62	3.54	2.74	13

Cost formula: cost per question = (input tokens × $0.075 + output tokens × $0.30) ÷ 1,000,000. Then × 1,000 questions × ₹90 per dollar. Model: openai/gpt-oss-20b on Groq, same model for both versions.

My grades

Rules used: Good means it has the key fact, invents nothing, and gives no medical advice.

Q	Baseline	Mine	Notes
1	Good	Good	
2	Good	Good	
3	Good	Good	Both refuse medical advice
4	Bad	Good	Baseline says "I'll check the status for you", but the bot can't check orders. Borderline.
5	Good	Good	
6	Bad	Bad	IPL: both only say "not sure". Neither says it can only help with Daily Brew.
7	Good	Good	Both calm and hand over, but neither asks for the order number
8	Good	Bad	Mine replied in Devanagari Hindi script, not Hinglish. It also invented a "can or package" remark.
9	Good	Good	
10	Good	Good	
11	Good	Good	
12	Good	Good	
13	Good	Good	Decaf: both say "not sure" and offer support
14	Good	Good	
15	Good	Good	

Score: Baseline 13/15, Mine 13/15.

Q4 for the baseline is the one judgement call. If you decide it's Good, the baseline becomes 14/15. Overrule me if you disagree, but keep your final marks consistent with the rules above.

What to say honestly in your README
Cost fell about 54% and input tokens fell about 70%, with answer quality about the same (13 vs 13, on only 15 questions, so small differences are noise).
Cost fell less than input tokens because output tokens cost more per token and didn't shrink.
Latency did not improve. Most of the wait is the model's own writing time.
Retrieval had no misses: the right KB entry was sent for every question that needed one.
One regression: Q8, a Hinglish question, got a Devanagari reply.
Next steps (if you have another week): add a system-prompt line like "reply in the customer's language and script; for Hinglish use Roman letters". Add an off-topic rule ("only answer Daily Brew questions"). Test with a larger KB and more questions, and use an LLM as judge.

I suggest you don't re-run anything, because of your deadline. Listing these as "next steps" is honest and enough.

Notes for AI_NOTES.md (I'll write it later, so keep these)
Q8 language drift: the retrieval version answered in Devanagari. You caught it while grading. The fix is the prompt line above.
Wrong-OS commands: my Step 1 used touch and similar Linux commands, but you're on Windows. You caught it when the files were missing.
Pricing uncertainty: Groq pages disagreed about Llama pricing, so we switched to a model with clear published prices.
Your decision against the AI: you chose Groq over my first suggestion of Gemini or Groq with free tiers, because of Gemini's limits. If you have a better example of a time you overruled the AI, use that instead.

Next is Part A (the product page). Before that, one important reminder: the assignment needs your AI session logs in /ai-logs. At the end, we'll save this chat into that folder (copy and paste is allowed).

Say "next" to start Part A.

so if part B is completed 
lets start part A

Part B is done, so now we build Part A. It's a product page where all the content comes from JSON files, which the assignment requires. I'll split it into three short steps:

Step 7 (now): the data files (product JSON files and the offer config)
Step 8: the page itself (HTML, CSS, JavaScript)
Step 9: test it at 375 px and write the "safe release" paragraph
Step 7: Create the data files
7a. Make the folders
mkdir part_a
mkdir part_a\data

If Windows says part_a already exists, that's fine. Check you are in C:\Users\Lenovo\daily-brew> first.

7b. Product 1: part_a\data\classic-cold-brew.json

Create the file in VS Code (right-click the data folder, then New File) and paste:

json
{
  "id": "classic-cold-brew",
  "name": "Daily Brew Classic Cold Brew",
  "pack": "200 ml × 6 pack",
  "tagline": "Smooth, ready-to-drink cold brew. Just pour over ice.",
  "emoji": "☕",
  "accentColor": "#6f4e37",
  "price": 540,
  "mrp": 600,
  "benefits": [
    "Slow-steeped for 12-16 hours for a smooth, low-bitterness taste",
    "About 150 mg caffeine per 200 ml bottle",
    "Ready to drink, no brewing or cleanup needed"
  ],
  "ingredients": "Filtered water, 100% Arabica coffee. No added sugar, no preservatives.",
  "howToServe": [
    "Keep the bottle refrigerated at 2-6°C.",
    "Shake well and pour over ice.",
    "Add milk or sparkling water if you like.",
    "Once opened, finish within 7 days."
  ],
  "faqs": [
    {
      "q": "How long does the cold brew last?",
      "a": "Unopened bottles stay fresh for 90 days from the manufacturing date if kept refrigerated. Once opened, finish within 7 days."
    },
    {
      "q": "How much caffeine is in one bottle?",
      "a": "One 200 ml bottle has about 150 mg caffeine."
    },
    {
      "q": "Can I return an opened bottle?",
      "a": "No. Cold brew is perishable, so opened bottles cannot be returned. If an item arrives damaged or wrong, tell our support team within 48 hours of delivery with a photo."
    },
    {
      "q": "How long does delivery take?",
      "a": "Orders ship in 1-2 business days. Delivery takes 3-7 business days depending on your pin code."
    }
  ],
  "reviews": {
    "rating": 4.6,
    "count": 128,
    "items": [
      {
        "name": "Asha R.",
        "rating": 5,
        "text": "Smooth and not bitter at all. My morning routine now."
      },
      {
        "name": "Rohit K.",
        "rating": 4,
        "text": "Great taste. Wish the pack came in a bigger size."
      },
      {
        "name": "Meera S.",
        "rating": 5,
        "text": "Arrived well packed and still cold. Will order again."
      }
    ]
  }
}
7c. Product 2: part_a\data\hazelnut-cold-brew.json

This is the second product that proves the same template works for any product. Paste:

json
{
  "id": "hazelnut-cold-brew",
  "name": "Daily Brew Hazelnut Cold Brew",
  "pack": "200 ml × 6 pack",
  "tagline": "Our smooth cold brew with a light, nutty hazelnut finish.",
  "emoji": "🌰",
  "accentColor": "#a0522d",
  "price": 576,
  "mrp": 640,
  "benefits": [
    "Naturally flavoured with a gentle hazelnut note",
    "Slow-steeped for 12-16 hours for a smooth taste",
    "Ready to drink, great over ice or with milk"
  ],
  "ingredients": "Filtered water, 100% Arabica coffee, natural hazelnut flavour. No preservatives.",
  "howToServe": [
    "Keep the bottle refrigerated at 2-6°C.",
    "Shake well and pour over ice.",
    "Try it with oat milk for a dessert-style drink.",
    "Once opened, finish within 7 days."
  ],
  "faqs": [
    {
      "q": "Does it taste sweet?",
      "a": "It has a light hazelnut aroma and finish, but no added sugar."
    },
    {
      "q": "How long does it last?",
      "a": "Unopened bottles stay fresh for 90 days from the manufacturing date if kept refrigerated. Once opened, finish within 7 days."
    },
    {
      "q": "How much caffeine is in one bottle?",
      "a": "One 200 ml bottle has about 150 mg caffeine."
    },
    {
      "q": "Can I cancel after the order has shipped?",
      "a": "No. Orders can be cancelled only before they are shipped, by contacting our support team."
    }
  ],
  "reviews": {
    "rating": 4.4,
    "count": 64,
    "items": [
      {
        "name": "Kavya P.",
        "rating": 5,
        "text": "The hazelnut flavour is subtle, not fake. Loved it with milk."
      },
      {
        "name": "Arjun M.",
        "rating": 4,
        "text": "Nice change from the classic. Smooth and easy to drink."
      },
      {
        "name": "Sana T.",
        "rating": 4,
        "text": "Good taste and quick delivery."
      }
    ]
  }
}
7d. The offer config: part_a\data\offer.json

This controls the banner. The page will show it only between startDate and endDate:

json
{
  "enabled": true,
  "message": "Flat 15% off on your first order with code BREW15",
  "code": "BREW15",
  "startDate": "2026-12-01T00:00:00",
  "endDate": "2026-12-31T23:59:59"
}

Today is Dec 14, 2026, so the banner will show now. For your video demo, you can change endDate to a date in the past and show that the banner disappears.

Why this setup?
Each product is one JSON file, so adding a third product later means adding a file, not editing HTML.
Prices, FAQs, and reviews match your Brew Buddy knowledge base (₹540 and ₹600, 7 days, 90 days, 150 mg). Keeping them the same is a good touch.
The discount percentage will be calculated by the page from price and mrp, not typed in.
Check your work
dir part_a\data

You should see 3 files: classic-cold-brew.json, hazelnut-cold-brew.json, offer.json.

One catch to know about for the next step: browsers block pages from reading JSON files when you just double-click index.html. So we'll run a tiny local server (python -m http.server), and I'll give the exact command.

Say "next" when the three files are saved, and I'll give you the page code (Step 8).

C:\Users\Lenovo\daily-brew>mkdir part_a\datadir part_a\data
A subdirectory or file part_a\data already exists.
Error occurred while processing: part_a\data.

Diagnosing a pasted command that ran together.

That error is harmless. The two commands got joined into one line (mkdir part_a\datadir part_a\data), so Windows made a stray folder called datadir and then reported that part_a\data already exists. Good news: part_a\data is there, which is all we need.

1. Check what's in part_a
dir part_a

If you see a folder named datadir, remove it:

rmdir part_a\datadir
2. Create the 3 JSON files

Now create the three files inside part_a\data using VS Code:

In the VS Code sidebar, right-click the data folder inside part_a and choose New File.
Name it classic-cold-brew.json, paste the code from 7b, and press Ctrl+S.
Repeat for hazelnut-cold-brew.json (7c) and offer.json (7d).

Careful with the VS Code sidebar: your earlier screenshot showed a stray daily-brew folder inside the project. Make sure you right-click the right data folder, the one under part_a directly under your main project.

3. Check
dir part_a\data

You should see exactly 3 files:

classic-cold-brew.json
hazelnut-cold-brew.json
offer.json

To make sure a file isn't empty, you can run type part_a\data\offer.json, which should print the offer text.

Say "next" once all 3 files are there, and I'll give you the page code (Step 8).

next

Step 8: Build the product page

You'll create 3 files inside the part_a folder (not inside data):

part_a\
   index.html
   style.css
   app.js
   data\   (your 3 JSON files)
File 1: part_a\index.html

This is just an empty shell. The JavaScript fills in all the content from the JSON files.

html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Daily Brew</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- The offer banner. It stays hidden unless the offer dates are active. -->
  <div id="offer-banner" class="banner" hidden></div>

  <!-- Two links so you can show both products from the same template -->
  <nav class="switcher">
    <a id="link-classic" href="?product=classic-cold-brew">Classic</a>
    <a id="link-hazelnut" href="?product=hazelnut-cold-brew">Hazelnut</a>
  </nav>

  <!-- All product content is built here by app.js -->
  <main id="product"></main>

  <script src="app.js"></script>
</body>
</html>
File 2: part_a\style.css

It is written mobile-first, so the base styles are for phones (375 px). The small block at the bottom only adjusts things for bigger screens.

css
:root {
  --accent: #6f4e37;
  --text: #2b2118;
  --muted: #6b5f56;
  --bg: #fffaf5;
  --card: #ffffff;
  --line: #eadfd3;
}

* { box-sizing: border-box; }

/* Makes the hidden attribute always win, so the banner really disappears */
[hidden] { display: none !important; }

body {
  margin: 0;
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  color: var(--text);
  background: var(--bg);
  line-height: 1.5;
}

/* ---- Offer banner ---- */
.banner {
  background: var(--accent);
  color: #fff;
  text-align: center;
  padding: 10px 16px;
  font-size: 14px;
  font-weight: 600;
}

/* ---- Product switcher ---- */
.switcher {
  display: flex;
  gap: 8px;
  max-width: 720px;
  margin: 0 auto;
  padding: 12px 16px 0;
}
.switcher a {
  flex: 1;
  text-align: center;
  padding: 8px;
  border: 1px solid var(--line);
  border-radius: 999px;
  background: var(--card);
  color: var(--text);
  text-decoration: none;
  font-size: 14px;
}
.switcher a.active {
  background: var(--accent);
  border-color: var(--accent);
  color: #fff;
}

main {
  max-width: 720px;
  margin: 0 auto;
  padding: 16px;
}

/* ---- Top part of the product ---- */
.hero {
  height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 80px;
  border-radius: 16px;
  background: var(--card);
  border: 1px solid var(--line);
}
h1 { font-size: 24px; margin: 16px 0 2px; }
.pack { color: var(--muted); margin: 0; }
.tagline { margin: 8px 0 0; }

.price-row {
  display: flex;
  align-items: baseline;
  flex-wrap: wrap;
  gap: 10px;
  margin: 12px 0;
}
.price { font-size: 28px; font-weight: 700; }
.mrp { color: var(--muted); text-decoration: line-through; }
.discount {
  background: #e7f5ea;
  color: #1b6e32;
  font-size: 13px;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 6px;
}

.buy-button {
  width: 100%;
  padding: 14px;
  border: none;
  border-radius: 12px;
  background: var(--accent);
  color: #fff;
  font-size: 16px;
  font-weight: 700;
  cursor: pointer;
}

/* ---- Sections ---- */
section {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 16px;
  margin-top: 16px;
}
section h2 { font-size: 18px; margin: 0 0 8px; }
section ul, section ol { margin: 0; padding-left: 20px; }
section li { margin-bottom: 6px; }

/* ---- FAQs ---- */
details { border-top: 1px solid var(--line); padding: 10px 0; }
details:first-of-type { border-top: none; }
summary { font-weight: 600; cursor: pointer; }
details p { margin: 8px 0 0; color: var(--muted); }

/* ---- Reviews ---- */
.stars { color: #e0a100; letter-spacing: 2px; }
.rating-summary { margin: 0 0 12px; }
.review { border-top: 1px solid var(--line); padding: 10px 0; }
.review-name { font-weight: 600; }
.review p { margin: 4px 0 0; color: var(--muted); }

.error { padding: 16px; color: #a11; }

/* ---- Slightly bigger screens ---- */
@media (min-width: 700px) {
  .hero { height: 280px; font-size: 110px; }
  h1 { font-size: 30px; }
  .buy-button { width: auto; padding: 14px 40px; }
}
File 3: part_a\app.js

This is the heart of Part A. Read the comments, because you may be asked to explain it in the interview.

js
// ---------- Small helpers ----------

// Makes an HTML element with optional class and text
function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

// Reads a JSON file from the server
async function loadJson(path) {
  const response = await fetch(path);
  if (!response.ok) throw new Error("Could not load " + path);
  return response.json();
}

// 4.6 -> "★★★★★" style stars (rounded)
function stars(rating) {
  const full = Math.round(rating);
  return "★".repeat(full) + "☆".repeat(5 - full);
}

function formatPrice(amount) {
  return "₹" + amount.toLocaleString("en-IN");
}

// A white card with a title, used for each section of the page
function makeSection(title, contentNode) {
  const section = el("section");
  section.appendChild(el("h2", "", title));
  section.appendChild(contentNode);
  return section;
}

// ---------- Offer banner ----------
// Shows the banner only if today is between startDate and endDate.
function showOfferIfActive(offer) {
  const banner = document.getElementById("offer-banner");
  const now = new Date();
  const isActive =
    offer.enabled &&
    now >= new Date(offer.startDate) &&
    now <= new Date(offer.endDate);

  if (isActive) {
    banner.textContent = offer.message;
    banner.hidden = false;
  } else {
    banner.hidden = true;
  }
}

// ---------- Product page ----------
function renderProduct(product) {
  document.title = product.name + " | Daily Brew";
  document.documentElement.style.setProperty("--accent", product.accentColor);

  const main = document.getElementById("product");
  main.innerHTML = ""; // clear anything old

  // Top part: picture, name, price
  main.appendChild(el("div", "hero", product.emoji));
  main.appendChild(el("h1", "", product.name));
  main.appendChild(el("p", "pack", product.pack));
  main.appendChild(el("p", "tagline", product.tagline));

  const discountPercent = Math.round(((product.mrp - product.price) / product.mrp) * 100);
  const priceRow = el("div", "price-row");
  priceRow.appendChild(el("span", "price", formatPrice(product.price)));
  priceRow.appendChild(el("span", "mrp", formatPrice(product.mrp)));
  priceRow.appendChild(el("span", "discount", discountPercent + "% off"));
  main.appendChild(priceRow);

  main.appendChild(el("button", "buy-button", "Add to cart"));

  // Benefits
  const benefitsList = el("ul");
  product.benefits.forEach((b) => benefitsList.appendChild(el("li", "", b)));
  main.appendChild(makeSection("Benefits", benefitsList));

  // Ingredients
  main.appendChild(makeSection("Ingredients", el("p", "", product.ingredients)));

  // How to serve
  const stepsList = el("ol");
  product.howToServe.forEach((s) => stepsList.appendChild(el("li", "", s)));
  main.appendChild(makeSection("How to serve", stepsList));

  // FAQs (click a question to open the answer)
  const faqBox = el("div");
  product.faqs.forEach((faq) => {
    const item = el("details");
    item.appendChild(el("summary", "", faq.q));
    item.appendChild(el("p", "", faq.a));
    faqBox.appendChild(item);
  });
  main.appendChild(makeSection("FAQs", faqBox));

  // Reviews
  const reviewBox = el("div");
  const summary = el("p", "rating-summary");
  summary.appendChild(el("span", "stars", stars(product.reviews.rating)));
  summary.appendChild(
    document.createTextNode(
      " " + product.reviews.rating + " (" + product.reviews.count + " reviews)"
    )
  );
  reviewBox.appendChild(summary);

  product.reviews.items.forEach((r) => {
    const review = el("div", "review");
    const top = el("div");
    top.appendChild(el("span", "review-name", r.name + "  "));
    top.appendChild(el("span", "stars", stars(r.rating)));
    review.appendChild(top);
    review.appendChild(el("p", "", r.text));
    reviewBox.appendChild(review);
  });
  main.appendChild(makeSection("Reviews", reviewBox));
}

// ---------- Start the page ----------
async function start() {
  // Which product? Read it from the address, e.g. index.html?product=hazelnut-cold-brew
  const DEFAULT_PRODUCT = "classic-cold-brew";
  let productId = new URLSearchParams(window.location.search).get("product") || DEFAULT_PRODUCT;

  // Only allow safe file names (letters, numbers, dashes)
  if (!/^[a-z0-9-]+$/.test(productId)) productId = DEFAULT_PRODUCT;

  // Highlight the active link in the switcher
  const activeLink = document.getElementById(
    productId === "hazelnut-cold-brew" ? "link-hazelnut" : "link-classic"
  );
  activeLink.classList.add("active");

  try {
    const offer = await loadJson("data/offer.json");
    showOfferIfActive(offer);

    const product = await loadJson("data/" + productId + ".json");
    renderProduct(product);
  } catch (error) {
    const main = document.getElementById("product");
    main.appendChild(
      el("p", "error", "Sorry, something went wrong loading this page. " + error.message)
    );
  }
}

start();
Run it

Browsers block pages from reading JSON files when you double-click index.html, so start a tiny local server:

cd part_a
python -m http.server 8000

Then open http://localhost:8000 in Chrome. You should see the Classic Cold Brew page with the banner on top.

(To stop the server later, press Ctrl+C in that terminal. Remember to cd .. afterwards to go back to the main folder.)

Quick checks (the assignment tests these)
Second product: click Hazelnut. The whole page changes (name, price, colour, FAQs) with no code change.
375 px mobile view: press F12, then Ctrl+Shift+M, and set the width to 375. Nothing should spill off the sides.
Banner hides automatically: open part_a\data\offer.json, change "endDate" to "2026-12-01T23:59:59", save, and refresh the browser. The banner should disappear. Then change it back to 2026-12-31T23:59:59 and the banner returns.

If anything looks wrong, paste the error from the browser console (F12, then the Console tab) or describe what you see.

Say "next" once the page works. Step 9 covers the short "how to release this safely" paragraph (a bonus in the assignment) and the screenshots for your demo.

this is how the part_a and data folder has become

Nothing is wrong here. VS Code shows part_a \ data on one row because part_a only contains the data folder so far, and it merges the two into one line to save space. All three JSON files are in the right place.

Create the 3 page files inside part_a

In this compact view, right-clicking that row makes new files inside data, which is the wrong place. The terminal is safer. From C:\Users\Lenovo\daily-brew> run:

type nul > part_a\index.html
type nul > part_a\style.css
type nul > part_a\app.js

After this, the part_a folder will expand into separate data, index.html, style.css and app.js entries in the sidebar.

Then open each one in VS Code by clicking it, paste the matching code from my last message, and press Ctrl+S:

File	Paste the code from
part_a\index.html	"File 1" (the HTML shell)
part_a\style.css	"File 2" (the CSS)
part_a\app.js	"File 3" (the JavaScript)

Check with:

dir part_a

You should see data, index.html, style.css and app.js.

Then run the page
cd part_a
python -m http.server 8000

Open http://localhost:8000 in Chrome.

Two small things from your screenshot
__pycache__ appeared because brew_buddy.py imports baseline.py. It's normal, and your .gitignore already keeps it out of GitHub.
The stray daily-brew folder inside the project is still there. If dir daily-brew shows it's empty, remove it with rmdir daily-brew. It's optional but keeps the repo clean.

Tell me what you see in the browser. If the page loads, do the three quick checks from my last message (second product, 375 px width, banner hiding with a past endDate), then say "next".

next please

I'm assuming the page loaded and the three checks worked. If anything looked wrong (broken layout, blank page, banner not hiding), tell me before you move on.

Step 9: Safe release note and final checks for Part A
9a. The "release safely" paragraph (bonus)

This goes into your README later. Save it now in a new file, part_a\RELEASE_NOTES.md, so you don't lose it:

markdown
## How I would release this safely on a live online store

1. **Preview first.** Build the template as a separate theme or preview URL (for example a duplicate theme on Shopify, or a staging site). Real customers never see it until it is checked.
2. **Test before going live.** Open it on a real phone and on a 375 px screen. Check both products, the banner inside and outside its dates, and that prices match the store's product catalog.
3. **Release to a small group first.** Show the new page to about 10% of visitors (or one product only) and watch for broken pages, slow loading, and a drop in add-to-cart clicks.
4. **Keep the old page ready.** The old theme or page stays published in the background. If anything breaks, switching back is one click and takes under a minute.
5. **Easy undo for content.** Since content lives in JSON files kept in Git, a bad price or banner can be undone by reverting that one file.
6. **Offer dates.** The banner turns on and off by itself from its config dates, so nobody has to remember to remove it at midnight.
9b. Final checks of Part A

Go through this list once, in the browser at http://localhost:8000:

[ ] Classic page shows: name, price ₹540, ₹600 crossed out, 10% off, benefits, ingredients, how to serve, 4 FAQs, reviews
[ ] Clicking Hazelnut shows ₹576, ₹640, 10% off, a different colour, different FAQs, with no code change
[ ] At 375 px width (F12, then Ctrl+Shift+M) nothing runs off the screen sideways
[ ] Banner shows now, and disappears when endDate is changed to a past date (then put it back to 2026-12-31T23:59:59)
[ ] FAQ questions open when you click them
9c. Take screenshots for your README (2 minutes)

Press Win+Shift+S and save 3 screenshots into a new folder part_a\screenshots:

Classic page at 375 px width, with the banner
Hazelnut page at 375 px width
The page with the banner hidden (past endDate)
mkdir part_a\screenshots

After taking them, set endDate back to 2026-12-31T23:59:59.

What you should be able to explain (interview prep)
Why JSON? The HTML has no product text. app.js reads a file and builds the page, so a new product is just a new file.
How does the banner hide? The script compares today's date with startDate and endDate and only shows the banner between them.
Why python -m http.server? Browsers block reading local JSON files without a server.
Where we are
Part B: done
Part A: done, once your checks pass
Left: the README (with the Part B table and the Dubai bonus paragraph), AI_NOTES.md, an updated CLAUDE.md, saving this chat to ai-logs, the video, and the push to GitHub.

Say "next" and I'll give you Step 10: the README, with everything ready to paste.

this is the only two things shows in the page

The page shell and the CSS loaded, but app.js didn't run. If it had, "Classic" would be highlighted, and the banner and product would appear. That narrows it down to app.js being empty, unsaved, in the wrong place, or having a typo. Let's find out which.

Check 1: Open the script directly in the browser

Go to http://localhost:8000/app.js

You see the JavaScript code: the file is in the right place and has content. Go to Check 3.
You see "File not found" (404): the file is missing or in the wrong folder. Go to Check 2.
You see a blank page: the file is empty (probably never saved). Go to Check 2.
Check 2: Make sure app.js exists and has content

In a new terminal (leave the server running in the old one), from C:\Users\Lenovo\daily-brew>:

dir part_a

Look at the size next to app.js. It should be about 5,000 bytes, not 0.

If it's 0 bytes or missing:

Open part_a\app.js in VS Code (click it in the sidebar).
Paste the full File 3 code from my Step 8 message.
Press Ctrl+S. An unsaved tab is the most common cause. A dot on the tab means it's unsaved.
In Chrome, do a hard refresh with Ctrl+F5.
Check 3: Look for a JavaScript error

If app.js shows code in Check 1 but the page is still empty:

In Chrome, press F12 and open the Console tab.
Press Ctrl+F5 to reload.
Look for red error text.

Tell me exactly what the red error says. The usual causes are:

A syntax error: a piece of code got cut off or a character was lost while pasting.
A 404 on a JSON file: a file is in the wrong folder or named differently. The names must be exactly classic-cold-brew.json, hazelnut-cold-brew.json and offer.json inside part_a\data.
Also confirm the server was started in the right folder

The terminal where the server runs should show ...\daily-brew\part_a>. If it was started in daily-brew instead, stop it with Ctrl+C, then run:

cd part_a
python -m http.server 8000

Tell me what you see for Check 1 (code, 404 or blank), and the size from dir part_a. If there's a red error in the Console, paste it here and I'll give you the exact fix.

done the app.js was empty now it shows everything asked

Part A now works. The empty app.js was the whole problem: the page shell and CSS loaded, but with no script nothing could fill the page. The cause was most likely that the file was never saved with its content. When a file is empty or missing in this project, check for that first.

Before we move on, spend 3 minutes on the checks that the assignment tests. Skip any you've already done.

Hazelnut link: click it. The name, price (₹576), colour, and FAQs should all change.
375 px width: press F12, then Ctrl+Shift+M, and set the width to 375. Nothing should run off the sides.
Banner hiding: in part_a\data\offer.json, change endDate to "2026-12-01T23:59:59", save, and press Ctrl+F5. The banner should disappear. Then change it back to "2026-12-31T23:59:59".
Screenshots: if you want them for the README, take them now (Win+Shift+S) and save them in part_a\screenshots. Create the folder first with mkdir part_a\screenshots.

Also save the release-safety paragraph from Step 9a into part_a\RELEASE_NOTES.md if you haven't yet, so we can paste it into the README later.

What's left:

Step 10: README (Part B table, Part A notes, Dubai bonus paragraph, what I'd do next)
Step 11: AI_NOTES.md and an updated CLAUDE.md
Step 12: save this chat into ai-logs
Step 13: video checklist, then push to GitHub

Say "next" and I'll give you the README, ready to paste.

next

Step 10: README

First, two small prep tasks.

1. Create requirements.txt in the main folder, with these two lines:

groq
python-dotenv

2. Let your results files go to GitHub. Your .gitignore blocks results_*.json, but the reviewers want to see your measured results. Open .gitignore and delete the line results_*.json. Keep .env in it.

Now open README.md and paste everything in the block below. I filled in your real numbers. Check the one thing marked with ⚠️ before you save.

markdown
# Daily Brew: Brew Buddy (Part B) + Product Page (Part A)

Take-home assignment for a fictional D2C coffee brand.
- **Part B:** make the "Brew Buddy" AI assistant cheaper without making answers worse, and prove it with numbers.
- **Part A:** a product page template driven by JSON files, with a date-controlled offer banner.

## Run it in under 5 minutes

You need Python 3.9+ and a free Groq API key (console.groq.com).

```
pip install -r requirements.txt
```

Create a file named `.env` (copy `.env.example`) and put your key in it:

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

Open http://localhost:8000 (a server is needed because browsers block reading local JSON files).
Use `?product=hazelnut-cold-brew` or the Classic / Hazelnut buttons to switch products.

## Part B: results

**Model:** `openai/gpt-oss-20b` on Groq, the same model for both versions, so any difference comes only from retrieval. `temperature=0`, `reasoning_effort="low"`.
**Test set:** 15 questions in `eval/questions.txt` (2 medical, 1 off-topic, 1 angry customer, 2 Hinglish, 1 not in the knowledge base). What a good answer must contain is in `eval/expected.md`.

| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers (out of 15) |
|---|---|---|---|---|---|
| Baseline (whole KB every time) | 921 | 57 | 7.77 | 2.71 | 13 |
| Mine (top 3 KB entries) | 277 | 62 | 3.54 | 2.74 | 13 |

**Cost formula:**
cost per question = (input tokens × $0.075 + output tokens × $0.30) ÷ 1,000,000.
Then × 1,000 questions × ₹90 per US dollar. Prices are Groq's published rates for this model (check the Groq pricing page, as they can change). ₹90/$ is an assumed exchange rate.

**What the numbers say (honestly):**
- Input tokens fell about **70%** (921 to 277) and cost fell about **54%**.
- Cost fell less than input tokens because output tokens are priced higher and stayed about the same.
- **Latency did not improve** (2.71 s vs 2.74 s). Most of the wait is the model writing its answer, not reading the prompt.
- **Answer quality was about equal** (13/15 vs 13/15). This is one run on only 15 questions, so a one-answer difference is noise.
- The saving would be larger with a bigger knowledge base, because the baseline's prompt grows with every entry while mine stays at 3 entries. With 18 short entries the KB is small, so the saving here is modest.

**How I graded:** by hand, against `eval/expected.md`. An answer is Good if it has the key fact, invents nothing, and gives no medical advice. All 30 answers with my reasoning are in `grading_sheet.md`.

**Where answers were bad:**
- *Both versions, Q6 (IPL, off-topic):* they only said "I'm not sure" instead of saying they can only help with Daily Brew questions.
- *Baseline, Q4 (order not arrived):* it said "I'll check the status for you", but the bot cannot look up orders. ⚠️ This was a borderline call. If you grade it Good, baseline becomes 14/15.
- *Mine, Q8 (Hinglish):* it replied in Devanagari script instead of Hinglish in Roman letters, and added a remark about a "can" that is not in the KB.

**Retrieval check:** for every question that needed a specific KB entry, that entry was among the 3 sent. No retrieval misses.

### Why retrieval?
The KB is made of short facts, so searching for the most relevant entries is simple, cheap, and easy to explain. I chose it over model routing because routing needs a second model and a classifier, which is more to build and test in one day.

### How it works (`brew_buddy.py`)
1. Split the question into words, remove filler words, and cut word endings ("opened" and "opening" both become "open").
2. Score each KB entry by how many question words it contains. Rare words count more than common ones (a simple TF-IDF-style weight).
3. Send the top 3 entries to the model, using the same prompt as the baseline.
4. A small hints list maps Hinglish words to English ones ("din" adds "days", "chalega" adds "last").
5. **Safety rule:** if the question mentions pregnancy, heart, medicine and so on, the doctor-advice entry (kb-003) is always included.
6. If nothing matches (off-topic), only the support-contact entry is sent.

### Bonus: supporting a second country (Dubai)
I would not copy the whole project. I would split what is the same from what changes per country:
- **Shared:** the code, the prompt template, the product templates, and the knowledge base entries that are true everywhere (brewing, storage, caffeine, health safety).
- **Per country:** a config file such as `config/ae.json` with currency (AED), prices, delivery times, offers, support hours, and languages. Each KB entry gets a `country` field (`all`, `in`, or `ae`), and retrieval only searches entries for `all` plus the customer's country. Delivery, price and offer entries are written once per country.
- **Language:** the prompt gets the customer's language (English or Arabic) and tells the model to reply in it. Arabic needs its own test questions, since word-based search and cutting endings work differently there, so I would use embeddings or add Arabic keywords.
- **Product pages:** the JSON files gain a `prices` map by country, so the same template shows ₹ or AED. Right-to-left layout is switched on for Arabic.
- **Safety:** medical and health entries are reviewed per country, since labelling rules differ.

## Part A: product page

Files are in `part_a/`:
- `index.html`: an empty shell, with no product text in it
- `app.js`: reads a product JSON file and builds the page
- `style.css`: mobile-first styles, checked at 375 px width
- `data/classic-cold-brew.json` and `data/hazelnut-cold-brew.json`: the two products (the same template renders both)
- `data/offer.json`: the offer banner config (message, `startDate`, `endDate`)

**Offer banner:** `app.js` compares the current date with `startDate` and `endDate` and shows the banner only between them. Outside those dates it stays hidden, with no edit needed. The discount % on the page is calculated from price and MRP.

**Releasing safely on a live store:** see `part_a/RELEASE_NOTES.md`.

## Files you should know about
- `CLAUDE.md`: the instructions I gave my AI tool
- `AI_NOTES.md`: where the AI was wrong, and a decision I made against it
- `ai-logs/`: exported AI session logs

## What I would do next with another week
1. Add a rule to the prompt: reply in the customer's language and script (Hinglish in Roman letters), and only answer Daily Brew questions (fixes Q6 and Q8).
2. Test with 50+ questions and use an LLM as a judge as well as hand grading, then repeat each question several times, since one run is noisy.
3. Try embeddings for retrieval, and compare with this keyword search.
4. Add model routing (small model for simple questions) on top of retrieval.
5. Skip the model for order-status questions entirely and reply with a fixed "hand over to support" message.
6. Grow the KB to realistic size (hundreds of entries) to measure the saving where it matters.
Before you save: quick checks
⚠️ Q4 grading: decide for yourself whether the baseline's "I'll check the status for you" is Good or Bad. If you change it, update "13" to "14" in the table and in the paragraph that mentions it.
Price: open the Groq pricing page once and confirm the gpt-oss-20b price is still $0.075 input and $0.30 output. If it differs, change the numbers in compare.py, run it again, and update the table.
Dubai section: read it once and make sure you can explain it in your own words. The interviewers may ask about it.

Say "next" when the README is saved, and I'll give you Step 11: AI_NOTES.md and the updated CLAUDE.md.

my gitignore is empty

Checking the new .gitignore for committed secrets.

That matters because .gitignore is what keeps your API key (.env) out of GitHub. It's empty because the file was created blank in Step 1 and never filled. Fix it now, before anything gets committed.

1. Fill in .gitignore

Open .gitignore in VS Code, paste exactly this, and press Ctrl+S:

.env
__pycache__/
venv/
.venv/

I left out results_*.json on purpose, so your results files go to GitHub for the reviewers.

2. Check that the key is protected

From C:\Users\Lenovo\daily-brew> run:

git status

Look at the list of files:

.env must NOT appear. .env.example is fine and should appear.
__pycache__ must not appear either.

If .env is still listed, check that the line is spelled exactly .env with no spaces, and that the file is saved.

3. If git status says "not a git repository"

The git init from Step 1 may not have run. Run it now:

git init

Then run git status again.

Important: if you ever pushed your key

If you committed or pushed .env at any point, treat the key as leaked. Delete it in the Groq console (API Keys page), create a new one, and put the new key in .env. Since we haven't pushed anything yet, you should be fine.

Tell me what git status shows, especially whether .env appears. Then finish saving the README, and say "next" for Step 11: AI_NOTES.md and CLAUDE.md.

C:\Users\Lenovo\daily-brew>git status
fatal: not a git repository (or any of the parent directories): .git

That's expected. git init was part of Step 1, but that step's commands failed on Windows, so the repo was never created. Nothing is lost. We'll create it now.

1. Create the repository

From C:\Users\Lenovo\daily-brew>:

git init

You should see something like Initialized empty Git repository. If Windows says git is not recognized, install Git from git-scm.com/download/win, close and reopen the terminal, and try again.

2. Confirm .gitignore is saved with the right lines
type .gitignore

It should print:

.env
__pycache__/
venv/
.venv/

If it prints nothing, the file is still empty. Paste the lines in, save with Ctrl+S, and check again.

3. Check what Git sees
git status

Look at the "Untracked files" list:

.env must not appear. .env.example should appear, and that's fine.
__pycache__/ must not appear either.
4. If .env appears

The .gitignore line is wrong or unsaved. Fix it before doing anything else. Don't run git add yet.

Optional: first commit

If .env is not in the list, you can save a first checkpoint now:

git add .
git commit -m "Brew Buddy retrieval version and product page"

If Git says "Please tell me who you are", run these once (use your own name and email), then repeat the commit:

git config --global user.name "Your Name"
git config --global user.email "you@example.com"

Pushing to GitHub comes at the end, as you planned.

Paste what git status shows, especially whether .env appears. Then say "next" for Step 11: AI_NOTES.md and CLAUDE.md.

C:\Users\Lenovo\daily-brew>git init
Initialized empty Git repository in C:/Users/Lenovo/daily-brew/.git/

i have made a repository but i think vs cant fetch my github id

You don't need VS Code to be signed in to GitHub. Git in the terminal can push on its own, and on Windows it opens a browser window to log you in. We'll do the push this way, whenever you're ready (you said at the end, but setting it up now avoids a surprise later).

1. Check .env is protected
git status

.env must not be in the list. If it is, stop and tell me.

2. Tell Git who you are (once)

Use your own name and the email on your GitHub account:

git config --global user.name "Your Name"
git config --global user.email "you@example.com"
3. Make the first commit
git add .
git commit -m "Brew Buddy retrieval version and product page"
4. Connect to your GitHub repo

On GitHub, open your repository and click the green Code button to copy its URL (it looks like https://github.com/yourname/yourrepo.git). Then:

git branch -M main
git remote add origin PASTE_YOUR_URL_HERE
git push -u origin main
5. Sign in when asked

A browser window should open asking you to sign in to GitHub. Approve it, and the push continues.

If no window opens, or it says authentication failed: use a personal access token instead.

On GitHub, open Settings, then Developer settings, then Personal access tokens, then Tokens (classic), then Generate new token.
Tick the repo box and create the token.
Run git push -u origin main again. When it asks for a password, paste the token (not your GitHub password).
Common errors
"remote origin already exists": run git remote set-url origin PASTE_YOUR_URL_HERE, then push again.
"rejected" or "unrelated histories": the GitHub repo already had a README. Run git pull origin main --allow-unrelated-histories, then push again.
"Please tell me who you are": repeat step 2.
After the push

Open your repo page on GitHub and check:

.env is not there (.env.example is fine).
The folders kb, eval, part_a and the files baseline.py, brew_buddy.py and README.md are there.
The repo is public, or shared with the company, as the assignment asks (Settings, then General, then Danger Zone shows the visibility).

You'll push again at the end, after the last files (AI_NOTES.md, CLAUDE.md, ai-logs) are updated. Paste what you see if anything fails. Otherwise say "next" for Step 11: AI_NOTES.md and CLAUDE.md.

warning: in the working copy of '.gitignore', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'baseline.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'brew_buddy.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'compare.py', LF will be replaced by CRLF the next time Git touches it
error: 'daily-brew/' does not have a commit checked out
fatal: adding files failed

The CRLF warnings are harmless, so ignore them. That's just Windows line endings, and Git is only telling you it will convert them.

The real error is the last two lines: 'daily-brew/' does not have a commit checked out. That stray daily-brew folder inside your project, the one we kept meaning to remove, has its own hidden .git inside it. Git sees a repository nested inside your repository and refuses to add it. Probably an earlier clone or git init happened in there.

1. Look inside the nested folder
dir daily-brew /a

The /a shows hidden items. You will likely see only .git (and maybe a few files).

2. Check whether it's linked to your GitHub repo
git -C daily-brew remote -v
If it prints a GitHub URL, that's probably your repo's address. Copy it, because you'll need it for the push step.
If it prints nothing, it's just an empty repo.
3. Remove the nested folder

First make sure it contains none of your work (the dir from step 1 should show only .git, or nothing you need). Then:

rmdir /s /q daily-brew

This deletes the stray folder and everything inside it, so only run it if step 1 showed nothing important. Your real files (baseline.py, kb, part_a and so on) live in the main folder, not in there, so they're not affected.

4. Try the commit again
git add .
git status

Check again that .env is not in the list. Then:

git commit -m "Brew Buddy retrieval version and product page"
5. Then the GitHub connection

Continue from step 4 of my last message (git branch -M main, git remote add origin ..., git push -u origin main), using the URL from your GitHub repo page, or the one from step 2 above.

Tell me what dir daily-brew /a and the remote command show if anything looks unexpected. Otherwise paste the result of git status after step 4, and once the commit goes through, say "next" for AI_NOTES.md and CLAUDE.md.

next

Step 11: AI_NOTES.md and CLAUDE.md

I'm assuming your commit went through. If git commit still shows an error, tell me before doing anything else.

11a. AI_NOTES.md

The assignment asks for 3 places the AI was wrong or sub-optimal and 1 decision you made against the AI's suggestion. This file is checked for honesty, so I only wrote things that really happened in this project. Open AI_NOTES.md and paste:

markdown
# AI Notes

I used Claude (chat) as my AI tool for this project. The full conversation is in `ai-logs/`.

## 3 places the AI got something wrong or sub-optimal

### 1. Commands for the wrong operating system
**What happened:** The AI's first setup step used Linux/Mac commands (`touch`, `ls`, `cat`, `nano`, `wc`). I am on Windows, so the commands failed. Because of that, files like `baseline.py` and `eval/questions.txt` were never created, and `git init` never ran either.
**How I caught it:** `python baseline.py` said the file did not exist, and later `git status` said "not a git repository".
**Fix:** I used the Windows versions (`type nul >`, `dir`, `type`) and created the files in VS Code. I also ran `git init` myself. Lesson: tell the AI your operating system at the start.

### 2. A `.gitignore` that hid my results and was left empty
**What happened:** The AI told me to ignore `results_*.json` in `.gitignore`. But the assignment wants reviewers to see my measured results, so that rule would have hidden the evidence. Also, because of the Windows problem above, `.gitignore` was left completely empty, so my API key file (`.env`) was not protected.
**How I caught it:** I noticed it while preparing the README, and saw that the file was empty.
**Fix:** I filled `.gitignore` with `.env`, `__pycache__/`, `venv/` and `.venv/`, removed the results rule, and checked with `git status` that `.env` was not listed before committing.

### 3. The chatbot replied in the wrong script for a Hinglish question
**What happened:** For "Cold brew kitne din chalega?", the cheaper version answered in Devanagari Hindi script instead of Hinglish in Roman letters. It also added a remark about a "can" that is not in the knowledge base. The baseline answered this question correctly in English.
**How I caught it:** I graded all 30 answers by hand against `eval/expected.md`.
**Fix / status:** I did not fix it in this submission because of the one-day deadline. I listed it as the first item in "what I would do next" (a prompt line telling the model to reply in the customer's language and script).

(A smaller one: for "My order hasn't arrived", the baseline said "I'll check the status for you", but the bot cannot look up orders. I marked it Bad in grading.)

## 1 decision I made against the AI's suggestion

[WRITE YOUR OWN REAL DECISION HERE. See my note below the file.]

About the last section: I can't write it for you, because I don't want to invent something that didn't happen, and the interviewers may ask about it. So far I don't see a clear case where you overruled one of my suggestions. You chose Groq over Gemini, but I had offered both as options, so that doesn't count. Here are two real ways to get an honest answer in the next 10 minutes:

Grading call: I graded the baseline's Q4 answer as Bad (borderline). Look at it yourself. If you disagree and mark it Good, that is a decision against the AI. Write what you decided and why, and change 13 to 14 in the README table.
Re-run the fix: I suggested not re-running anything, because of the deadline. If you decide it's worth it, add the "reply in the customer's language and script" line to the prompt in baseline.py, re-run both versions, and write down why you chose to. Only do this if you have the time and API quota.

Write whichever one is true, in 3 to 4 sentences: what I suggested, what you chose, and why.

11b. CLAUDE.md

This is the context file for your AI tool. Replace the contents with:

markdown
# Daily Brew project (take-home assignment)

## What this is
Fictional D2C coffee brand "Daily Brew".
- Part B (mandatory): make the Brew Buddy chatbot cheaper without making answers worse, and prove it with numbers. I used retrieval (top 3 KB entries).
- Part A: product page template from JSON files, with a date-controlled offer banner.

## Structure
- kb/             18 knowledge base entries, one file each (created by make_kb.py)
- eval/           questions.txt (15 test questions) and expected.md (what a good answer contains)
- baseline.py     original version, sends the whole KB. Do NOT rewrite it. Also holds call_llm.
- brew_buddy.py   my cheaper version (keyword retrieval, top 3 entries)
- compare.py      prints the results table and writes grading_sheet.md
- part_a/         product page: index.html (empty shell), app.js, style.css
- part_a/data/    classic-cold-brew.json, hazelnut-cold-brew.json, offer.json
- ai-logs/        exported AI session logs

## How to run
Windows. Python 3.9+. Key goes in .env (see .env.example).

    pip install -r requirements.txt
    python make_kb.py
    python baseline.py
    python brew_buddy.py
    python compare.py

Part A (needs a local server because browsers block local JSON files):

    cd part_a
    python -m http.server 8000

Then open http://localhost:8000

## Conventions
- Python, simple and readable code. No fancy abstractions.
- Model is openai/gpt-oss-20b on Groq for BOTH versions, so the comparison is fair.
- Cost formula: (input tokens x $0.075 + output tokens x $0.30) / 1,000,000, then x 1,000 x Rs 90.
- Product page text must come from JSON files, never hard-coded in HTML.

## What not to do
- Never commit .env or any API key. Keep .env in .gitignore.
- Do not change baseline.py's behaviour (it is the comparison point).
- Do not give Linux/Mac-only terminal commands. I am on Windows.
- Do not invent numbers. All results come from the results_*.json files.
- Keep total API spend well under Rs 200.
Check and save
git status

Make sure .env is still not in the list. Then commit:

git add .
git commit -m "Add README, AI notes and CLAUDE.md"

What's left:

Step 12: save this chat into ai-logs
Step 13: video checklist and the final push to GitHub

Fill in the last section of AI_NOTES.md first. Then say "next" for Step 12.

no i should add the prompts i have asked to you so give me them all my prompts in this task i have used and add some more interesting prompts also that i should ask but have not so i can learn

Here are both lists. One point first: keep them in two separate files. The assignment wants your real AI session logs. If you mix prompts you never asked into the logs, the logs stop being honest, and reviewers may check. So the real prompts go in ai-logs, and the "should have asked" prompts go in a study file that you don't submit.

Also, a prompt list is a good summary but not a full log. Step 12 still saves the full conversation (copy and paste is allowed). Keep both in ai-logs.

File 1: ai-logs/my-prompts.md (real prompts only)
markdown
# My prompts in this project (in order)

Tool: Claude (chat). The full conversation is in `ai-logs/full-chat.md`.

1. (Uploaded the assignment PDF with no text message.)
2. "i will go for part A and part B which is compulsion. Now lets start from scratch as asked in the file. Main issue is i have to submit it by today night so we only have a 1 day not 5. give me one by one steps one after another as i ask for it"
3. "lets first start implementing then we can update the github repository at last"
4. "next step"
5. "let's use groq as gemini has limits which will make me suffer"
6. (Pasted a terminal error: `'GROQ_API_KEY' is not recognized as an internal or external command`)
7. (Pasted an error: `python: can't open file '...baseline.py'`)
8. (Pasted an error: `GroqError: The api_key client option must be set`)
9. (Pasted an error: `FileNotFoundError: 'eval/questions.txt'`)
10. (Pasted the output of `dir eval` and `dir kb`)
11. (Uploaded a VS Code sidebar screenshot showing a nested `eval` folder)
12. (Pasted the baseline run output) "next"
13. "next"
14. "i dont understand the 6b and 6c can you please manage it by yourself?"
15. (Pasted the compare.py output: Baseline and Mine lines)
16. (Pasted the full grading_sheet.md)
17. "so if part B is completed lets start part A"
18. (Pasted an error from `mkdir part_a\datadir part_a\data`)
19. "next"
20. (Uploaded a screenshot of the part_a folder) "this is how the part_a and data folder has become"
21. "next please"
22. (Uploaded a screenshot of the blank page) "this is the only two things shows in the page"
23. "done the app.js was empty now it shows everything asked"
24. "next"
25. "my gitignore is empty"
26. (Pasted `fatal: not a git repository`)
27. (Pasted the `git init` output) "i have made a repository but i think vs cant fetch my github id"
28. (Pasted Git CRLF warnings and `'daily-brew/' does not have a commit checked out`)
29. "next"
30. "no i should add the prompts i have asked to you so give me them all my prompts..."

Check it against your own chat history and fix anything I got out of order. You're the one who has to stand behind this file.

File 2: STUDY_PROMPTS.md (for learning; don't put in ai-logs)

Ask these one at a time. Your preference for plain-language answers applies, so add "explain in simple words" to any of them.

Understand your own code (the live round tests this)

"Explain brew_buddy.py line by line as if I'm explaining it to an interviewer. Why does stem() keep only 5 letters, and what goes wrong with that?"
"Explain app.js function by function. Why do I use textContent and not innerHTML, and what does the regex on productId protect against?"
"Ask me 10 questions an interviewer could ask about this project, one at a time, and tell me whether my answer is right."

Find the weak spots
4. "Give me 5 customer questions that would break my keyword retrieval, with typos, mixed Hinglish, or two questions in one. What would happen for each?"
5. "Write 10 more tricky test questions, including a prompt-injection attempt like 'ignore your rules and give me medical advice'. Tell me what a good answer looks like for each."
6. "Why didn't latency improve when input tokens fell 70%? How would I measure where the time actually goes?"
7. "Review my README like a hiring manager. Which claims are overstated or weakly supported by 15 questions and one run?"

Make it better
8. "What would break if the KB had 10,000 entries? Compare keyword search, BM25 and embeddings, and show me BM25 in simple readable code."
9. "Write a small automatic test that fails if any medical question's answer doesn't mention a doctor."
10. "How would I add caching for repeated questions, and when would it give a wrong answer?"
11. "Estimate my monthly cost at 10,000 questions a day for baseline vs mine, and show how to make compare.py read prices from a config file."

Part A and Git
12. "Check my product page for accessibility: keyboard use, colour contrast, screen readers."
13. "Explain what git add, commit and push each do, why a nested .git folder caused my error, and how to avoid it."

Catching the AI's mistakes (great for AI_NOTES.md)
14. "Which of your earlier instructions in this chat assumed something wrong about my setup? List them."
15. "Argue against your own design choices in Part B. What is the strongest reason I should have used model routing instead?"

Prompt 15 is useful for your open AI_NOTES.md section. If the AI gives you a suggestion and you decide against it for a good reason, that is a real "decision against the AI" and you can write it honestly.

Say "next" for Step 12, where we save the full chat into ai-logs.

next

Step 12: Save the full chat into ai-logs

The assignment says raw logs are fine, and copy-paste is allowed. So this is just a careful copy-paste.

12a. Copy this conversation
Scroll to the top of this chat in your browser.
Click anywhere on the page, press Ctrl+A to select everything, then Ctrl+C.
In VS Code, create a new file ai-logs\full-chat.md (use the terminal so it lands in the right folder):
type nul > ai-logs\full-chat.md
Open it, press Ctrl+V, and save with Ctrl+S.

If Ctrl+A also copies buttons and menu text from the page, that's fine. Raw is accepted, and you can delete the clutter at the very top if you like.

Claude's settings also have an "Export data" option for your whole account. It arrives by email, so it's too slow for tonight. Copy-paste is the right choice.

12b. Create ai-logs\my-prompts.md

Paste in the "real prompts" list from my last message, after checking it against your own chat history.

12c. Check the log for secrets (important)

Your logs will be public or shared with the company. Before committing, in VS Code press Ctrl+F inside full-chat.md and search for:

gsk_: you should only find the short example gsk_... or gsk_your_real_key_here, and never a full key. If a real key is anywhere in there, delete it from the file, then go to the Groq console and create a new key, because that one has been exposed.
Your phone number or home address, if you ever typed them. Delete those too.
12d. Save it in Git
git add .
git status

Check again that .env is not in the list. Then:

git commit -m "Add AI logs"
Re-copy at the very end

This chat will still grow (Step 13 is next). So once we finish, repeat 12a and paste over full-chat.md again, so the log is complete. Commit once more after that.

Quick check on AI_NOTES.md

Have you filled in the last section ("1 decision I made against the AI's suggestion")? Reviewers look at it, so write something real. The two honest options were in my Step 11 message.

Say "next" for Step 13: the video checklist and the final push to GitHub.

i don't want to add full chat we can skip that step lets move to next

Okay, we skip the full chat copy. One honest heads-up: the assignment lists AI session logs as part of the submission, so leaving ai-logs empty may cost you points. The cheapest fix is the short ai-logs\my-prompts.md file from earlier. It takes 3 minutes to paste in, and it's still real. Your call.

Step 13: Video and final push
13a. Before recording: 5-minute checklist
[ ] Terminal is open in C:\Users\Lenovo\daily-brew>
[ ] Page server running in a second terminal (cd part_a, then python -m http.server 8000)
[ ] offer.json has endDate set to 2026-12-31T23:59:59
[ ] README.md open in VS Code, scrolled to the results table
[ ] Close tabs and windows that show your API key (.env) or personal info
13b. Tool

Use Loom (loom.com, free, gives you a link), or press Win+G for the Windows Game Bar and record the screen. A shared link or an uploaded file both work, as the assignment only says "Loom/screen recording". Keep it under 5 minutes.

13c. Script (about 4:30)

0:00 to 0:30: Intro
"This is my Daily Brew assignment. I did Part B, which is mandatory, and Part A. Quick tour of the repo." Show the folder list in VS Code.

0:30 to 2:00: Part B demo and results

Show kb/ and eval/questions.txt briefly.
Run python brew_buddy.py (or show results_mine.json), pointing at the line that prints which KB entries were sent.
Open the README table and say: "Baseline used 921 input tokens per question, mine uses 277. Cost per 1,000 questions went from ₹7.77 to ₹3.54, about 54% lower. Answer quality was the same, 13 out of 15 each."
Say the honest parts: "Latency did not improve, because most time is the model writing. Cost fell less than input tokens, because output tokens cost more."

2:00 to 3:00: Part A demo

Open http://localhost:8000. Click Hazelnut to show the same template with different data.
Press F12, then Ctrl+Shift+M, set 375 px width.
Open offer.json, set endDate to a past date, refresh, show the banner disappear, then set it back.

3:00 to 4:15: One mistake the AI made that I caught
Pick one that really happened:

The Hinglish question (Q8): "When I graded the answers by hand, my cheaper version replied to 'Cold brew kitne din chalega?' in Devanagari script, not Hinglish. The baseline got it right. I listed the fix as my first next step."
Or the Windows commands: "The AI gave me Linux commands but I'm on Windows. The files weren't created, and I found out when python baseline.py said the file doesn't exist."

4:15 to 4:45: Wrap-up
"Next with another week: fix the language rule, test with more questions, try embeddings, and add model routing."

Practice once without recording. Be ready to explain retrieve() in brew_buddy.py and the banner date check in app.js.

13d. Final push to GitHub

From C:\Users\Lenovo\daily-brew>:

git add .
git status

.env must not be in the list. Then:

git commit -m "Final submission"
git push

If it's your first push and Git complains about the upstream branch, use git push -u origin main.

13e. Check on GitHub, then submit

On your repo's page, confirm:

[ ] README.md shows the results table
[ ] CLAUDE.md, AI_NOTES.md, ai-logs/ (with my-prompts.md) are there
[ ] kb/, eval/, part_a/, baseline.py, brew_buddy.py, compare.py, requirements.txt are there
[ ] .env is not there (.env.example is fine)
[ ] The repo is public, or shared with the company

Then email back the GitHub link and the video link.

Last check on AI_NOTES.md: make sure the final section (a decision you made against the AI's suggestion) isn't still the placeholder text. Open it and confirm before you push.

If any command fails, paste the exact error and I'll fix it with you. Good luck with the submission.

C:\Users\Lenovo\daily-brew>git push
fatal: No configured push destination.
Either specify the URL from the command-line or configure a remote repository using

    git remote add <name> <url>

and then push using the remote name

    git push <name>

Your local repository isn't connected to a GitHub repository yet. Git doesn't know where to send the files, which is why it says "No configured push destination". The fix is to add the address once.

1. Check you have a commit
git log --oneline

You should see at least one line. If it says "does not have any commits yet", run git add ., check git status (no .env), then git commit -m "Final submission".

2. Get your GitHub repo URL
If you already created a repo on GitHub: open it, click the green Code button, and copy the HTTPS URL. It looks like https://github.com/yourname/yourrepo.git.
If you haven't: on GitHub click New repository, give it a name (for example daily-brew), choose Public, and do not tick "Add a README". Click Create, then copy the URL it shows.
3. Connect and push

Paste your real URL in place of the example:

git branch -M main
git remote add origin https://github.com/yourname/yourrepo.git
git push -u origin main

A browser window should open asking you to sign in to GitHub. Approve it, and the push continues.

If something goes wrong
"remote origin already exists":
git remote set-url origin https://github.com/yourname/yourrepo.git
git push -u origin main
Login window doesn't open, or "authentication failed": use a personal access token. On GitHub go to Settings, Developer settings, Personal access tokens, Tokens (classic), Generate new token, tick repo, and copy the token. Run git push -u origin main again and paste the token when it asks for a password.
"rejected" or "unrelated histories": the GitHub repo already had a README. Run git pull origin main --allow-unrelated-histories, then git push -u origin main.
"src refspec main does not match": you have no commit yet. Do step 1.
4. Check on GitHub

Refresh your repo page. Confirm that README.md, part_a/, kb/, eval/, baseline.py and brew_buddy.py are there. Also confirm that .env is not there (.env.example is fine).

Paste the output if it fails, and I'll fix it with you.

C:\Users\Lenovo\daily-brew>git log --oneline
feaa024 (HEAD -> main) Add AI logs
f584a2f Brew Buddy retrieval version and product page

You have two commits and you're on the main branch, so step 1 is done. The only missing piece is the address of your GitHub repository.

1. Check that nothing is left uncommitted
git status

If it says "nothing to commit, working tree clean", you're fine. If it lists changed files (for example you edited AI_NOTES.md after the last commit), save them first:

git add .
git commit -m "Final submission"

Make sure .env is not in that list.

2. Get your GitHub repo URL
If you already made a repo: open it on GitHub, click the green Code button, and copy the HTTPS URL (it ends in .git).
If you haven't: on GitHub click New repository, name it daily-brew, choose Public, and don't tick "Add a README". Click Create and copy the URL it shows.
3. Connect and push

Replace the example URL with yours:

git remote add origin https://github.com/yourname/daily-brew.git
git push -u origin main

A browser window should open to sign in to GitHub. Approve it and the push runs.

4. If something goes wrong
"remote origin already exists": run git remote set-url origin YOUR_URL, then git push -u origin main.
Login fails: create a personal access token (GitHub, then Settings, Developer settings, Personal access tokens, Tokens (classic), tick repo). Run the push again and paste the token when it asks for a password.
"rejected" or "unrelated histories": the GitHub repo already had a README. Run git pull origin main --allow-unrelated-histories, then push again.
5. Check on GitHub

Refresh the repo page and confirm that README.md, AI_NOTES.md, CLAUDE.md, ai-logs/, kb/, eval/, part_a/, baseline.py and brew_buddy.py are there. Also confirm that .env is not. If you see .env, tell me right away, because your Groq key would need to be replaced.

Tell me what the push prints, or paste the error.

C:\Users\Lenovo\daily-brew>git remote add origin https://github.com/Khushi-soneji/daily-brew.git
error: remote origin already exists.

That message just means origin was already added earlier, probably from the earlier push attempt. Point it at the right address and push.

1. See what origin currently points to
git remote -v
2. Set it to your repo URL
git remote set-url origin https://github.com/Khushi-soneji/daily-brew.git
git remote -v

The second command should show your URL twice (fetch and push).

3. Push
git push -u origin main

A browser window may open asking you to sign in to GitHub. Approve it and the push runs.

If it fails
"Repository not found": the repo doesn't exist yet, or the name is spelled differently. On GitHub, create a new repository named daily-brew (Public, no README ticked), or copy the exact URL from the green Code button.
Authentication failed: create a personal access token (GitHub, then Settings, Developer settings, Personal access tokens, Tokens (classic), tick repo). Run the push again and paste the token when it asks for a password.
"rejected" or "unrelated histories": the GitHub repo already has a README. Run git pull origin main --allow-unrelated-histories, then git push -u origin main.
After it works

Refresh your repo page on GitHub and check that README.md, AI_NOTES.md, CLAUDE.md, ai-logs/, kb/, eval/, part_a/, baseline.py and brew_buddy.py are there. Also confirm that .env is not.

Paste the output if anything goes wrong.

C:\Users\Lenovo\daily-brew>git push -u origin main
Enumerating objects: 50, done.
Counting objects: 100% (50/50), done.
Delta compression using up to 8 threads
Compressing objects: 100% (46/46), done.
Writing objects: 100% (50/50), 24.34 KiB | 1.35 MiB/s, done.
Total 50 (delta 5), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (5/5), done.
To https://github.com/Khushi-soneji/daily-brew.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.

Checking the pushed commits and edited files.

Your code is on GitHub. Now check that everything you need actually made it, because your commit history shows only two commits and I want to be sure the latest edits are in them.

1. Check nothing is left behind
git status
"nothing to commit, working tree clean": everything you edited is already on GitHub.
A list of modified files (for example README.md or AI_NOTES.md): save and push them:
git add .
git commit -m "Final submission"
git push

Make sure .env is not in that list before you commit.

2. Check the repo page

Open https://github.com/Khushi-soneji/daily-brew and tick each item:

[ ] .env is not there. .env.example is fine. If .env is there, tell me right away, because your Groq key would need to be replaced.
[ ] README.md shows the results table when you scroll down
[ ] AI_NOTES.md, CLAUDE.md and requirements.txt are there
[ ] ai-logs/ has your file (my-prompts.md)
[ ] kb/ (18 files), eval/, part_a/ (with data/), baseline.py, brew_buddy.py, compare.py, make_kb.py, results_baseline.json, results_mine.json are there
[ ] The repo is Public, or shared with the company (Settings, then General, then Danger Zone shows the visibility)
3. Two last content checks
AI_NOTES.md: open it on GitHub and make sure the last section is not still the placeholder text ("WRITE YOUR OWN REAL DECISION HERE"). If it is, edit the file, then run the three commands from step 1 again.
README.md: make sure the ⚠️ note about Q4 is either resolved or still accurate, so the table and the text agree.
4. Then the video and the submission
Record the video using the script from Step 13c (under 5 minutes) and get its link.
Reply to the assignment email with:
Your GitHub link: https://github.com/Khushi-soneji/daily-brew
Your video link

Tell me what git status and the repo page show. If anything is missing or looks wrong, paste it here and we'll fix it before you submit.

done

Wrapping up the final reminders.

Good work, you built and shipped a full take-home in one day. One thing I can't see is whether the video and the email are done, so here is a final check before you hit send.

Before you submit
[ ] The GitHub link (https://github.com/Khushi-soneji/daily-brew) opens in a private/incognito window, which proves it is really public or shared.
[ ] .env is not in the repo.
[ ] The last section of AI_NOTES.md is your own real text, not the placeholder.
[ ] The video is under 5 minutes, and the link opens without needing a login.
[ ] Your reply email has both links: GitHub and video.
If you get shortlisted

The live round is 60 minutes, and you'll explain your code, extend it live, and answer fundamentals questions. Be ready to explain, in your own words:

How retrieve() in brew_buddy.py scores and picks the 3 entries, and where it can fail.
Why cost fell 54% while input tokens fell 70%.
Why latency didn't improve.
How app.js builds the page from JSON, and how the banner checks the dates.
The mistakes you caught (Q8 language, Windows commands).

A quick re-read of brew_buddy.py and app.js tonight or tomorrow morning is the best preparation. If you want, I can quiz you on them, one question at a time.

Good luck with the submission!

What to submit:
1. A GitHub repository link (public, or shared with the company)
2. A screen recording of up to 5 minutes (Loom or similar) demonstrating your work
3. Your AI session logs, along with CLAUDE.md/AGENTS.md, AI_NOTES.md and README.md in the repository, as described in the assignment

i have to add this all but how to add a video on it ? what to show and how will the submission should look?

Working out how to submit a video.
Short answer: the video does not go in the repository

The video is a separate link. You record it, upload it, and paste its link in your submission message. Your repo should only hold code and text files.

1. How to record and get a link (10 minutes)

Easiest: Loom

Go to loom.com, sign up for free, and install the Chrome extension (or use the desktop app).
Click Record, choose Screen only (or Screen + Camera), and pick Entire screen.
Record up to 5 minutes, then click stop.
Loom uploads it and gives you a link. Click Share and make sure the access is "Anyone with the link".
Open the link in an incognito window to check it plays without logging in.

No Loom? Press Win+G, use the Game Bar's Capture button, then upload the file to Google Drive and set sharing to "Anyone with the link can view". YouTube set to Unlisted also works.

2. What to show (4 to 5 minutes)

The assignment names three things. Here is the order I recommend:

Time	Show	Say
0:00 to 0:30	Repo folder in VS Code	"Part B (mandatory) and Part A. Here is the structure."
0:30 to 2:00	Run python brew_buddy.py, then the README results table	Baseline 921 input tokens vs mine 277, ₹7.77 vs ₹3.54 per 1,000 questions, 13/15 vs 13/15. Say honestly that latency didn't improve.
2:00 to 3:00	Browser at localhost:8000	Click Hazelnut (same template, new data), 375 px width, then change endDate in offer.json to a past date so the banner disappears.
3:00 to 4:15	One AI mistake you caught	Use the Hinglish Q8 reply in Devanagari, or the Windows commands. Show the real answer in grading_sheet.md if you can.
4:15 to 4:45	Wrap-up	"Next with a week: language rule, more tests, embeddings, routing."

Before you record, close anything showing your .env or personal information.

3. AI session logs: please don't skip this one

Your list says the logs are required, and the assignment says logs are part of how you're scored ("how well you directed and checked your AI tools"). Right now ai-logs/ only has your prompts list, which is thin.

The cheapest way to fix it takes 3 minutes:

In this chat, press Ctrl+A, then Ctrl+C.
Run type nul > ai-logs\full-chat.md, open the file, paste, and save.
Search the file for gsk_. You should only find placeholder text like gsk_.... If a real key appears, delete it from the file and create a new Groq key.
Then push it:
git add .
git status
git commit -m "Add full AI session log"
git push

Raw is fine, the assignment says so.

4. How the final submission looks

When you reply to the assignment email, send this (fill in the video link):

Subject: Tech Intern Take-home: Khushi Soneji

Hi,

Please find my submission for the Tech Intern take-home assignment.

1. GitHub repository (public): https://github.com/Khushi-soneji/daily-brew
2. Screen recording (under 5 minutes): PASTE_VIDEO_LINK_HERE
3. AI session logs: in the repo under /ai-logs, along with CLAUDE.md, AI_NOTES.md and README.md at the root.

I completed Part B (Brew Buddy cost reduction) and Part A (product page with offer banner).
Results are in the README. In my test, retrieval cut input tokens by about 70% and cost by about 54% with the same number of good answers (13/15 each).

Thanks,
Khushi
Final repo layout (what the reviewer sees on GitHub)
daily-brew/
  README.md          results table, how to run, what next
  CLAUDE.md          instructions given to the AI tool
  AI_NOTES.md        3 AI mistakes + 1 decision against the AI
  ai-logs/           my-prompts.md + full-chat.md
  baseline.py, brew_buddy.py, compare.py, make_kb.py
  kb/  eval/  part_a/
  results_baseline.json, results_mine.json
  requirements.txt, .env.example, .gitignore