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