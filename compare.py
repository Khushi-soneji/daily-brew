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