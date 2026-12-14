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