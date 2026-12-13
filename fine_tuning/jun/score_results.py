#!/usr/bin/env python3
"""Score fine-tuned and baseline results on the fine-tuning test split.

Usage, from anywhere in the repo:
    python3 fine_tuning/jun/score_results.py qwen3-8b mistral-small-24b-instruct-2501 saullm-54b-instruct

For each model and benchmark, the test IDs are the keys of the fine-tuned result
file, and the baseline is scored on the same IDs. Rules (see README.md, "Scoring"):
- Use the text after the last </think>. A thinking-on answer with no </think> was
  cut off and counts as wrong.
- Use the last line that contains "Final Answer Option(s):" or "Final Answer:".
  If nothing follows the colon, use the next non-empty line. Markdown bold and
  angle brackets around the answer are ignored.
- LEET-Arg: compare the set of statement labels with the gold choice. An answer
  given as a choice number (1 to 5 or a circled number) is mapped to its labels.
- MBE: only the first letter A to D counts.
- LegalBench: the answer must name exactly one label. Gold labels come from
  Sebastian's *_cleaned_baseline_with_explanations.json files.
- Answers that can't be parsed count as wrong.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BENCH = ROOT / "benchmarks"
CIRCLED = "①②③④⑤"
ANSWER_LINE = re.compile(r"final answer(?: option(?:\(s\))?)?[\s*_]*:", re.I)
BENCHMARKS = {
    "legalbench_legal_reasoning_causality": "causality",
    "legalbench_privacy_policy_entailment": "privacy",
    "leet_arg": "leet",
    "mbe-exam-questions": "mbe",
}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def gold_labels():
    leet = {}
    for row in load(BENCH / "LEET_Arg_Questions_cleaned.json"):
        parts = re.split(f"([{CIRCLED}])", row["original_question"].split("<choices>")[-1])
        choices = {CIRCLED.index(parts[i]) + 1: frozenset(re.findall(r"\(([a-e])\)", parts[i + 1]))
                   for i in range(1, len(parts) - 1, 2)}
        leet[row["id"]] = (choices.get(int(row["answer"])), choices)
    lb = lambda stem: {str(r["index"]): r["answer"] for r in
                       load(BENCH / f"{stem}_cleaned_baseline_with_explanations.json")}
    mbe = {f"{r['domain']}_{int(r['question_number']):03d}": r["correct_answer"]
           for r in load(BENCH / "MBE-exam-questions_distilled_dataset_cleaned.json")}
    return {"leet": leet, "causality": lb("LegalBench_legal_reasoning_causality"),
            "privacy": lb("LegalBench_privacy_policy_entailment"), "mbe": mbe}


def final_answer(response: str, thinking_on: bool) -> str | None:
    if thinking_on and "</think>" not in response:
        return None  # cut off before the answer
    lines = response.split("</think>")[-1].splitlines()
    hits = [i for i, line in enumerate(lines) if ANSWER_LINE.search(line)]
    if not hits:
        return None
    i = hits[-1]
    rest = ANSWER_LINE.split(lines[i], maxsplit=1)[-1].strip()
    if not re.sub(r"[\s*#_`>]", "", rest):
        following = [line for line in lines[i + 1:] if line.strip()]
        rest = following[0].strip() if following else ""
    return rest


def parse(kind, answer, qid, gold):
    if not answer:
        return None
    if kind == "leet":
        labels = frozenset(re.findall(r"\(([a-e])\)", answer))
        if labels:
            return labels
        numbers = [CIRCLED.index(c) + 1 for c in answer if c in CIRCLED] or \
                  [int(n) for n in re.findall(r"\b([1-5])\b", answer)]
        return gold["leet"][qid][1].get(numbers[0]) if numbers else None
    if kind == "mbe":
        letters = re.findall(r"\b([A-D])\b", answer)
        return letters[0] if letters else None
    options = ["Yes", "No"] if kind == "causality" else ["Correct", "Incorrect"]
    named = [o for o in options if re.search(rf"\b{o}\b", answer, re.I)]
    return named[0] if len(named) == 1 else None


def score(results, ids, kind, gold, thinking_on):
    right = unparsed = 0
    for qid in ids:
        want = gold["leet"][qid][0] if kind == "leet" else gold[kind][qid]
        got = parse(kind, final_answer(results[qid].get("response", ""), thinking_on), qid, gold)
        unparsed += got is None
        right += got == want
    return right, unparsed


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("models", nargs="+", help="model folder names under experimental_results/fine-tuning/<benchmark>/")
    parser.add_argument("--results", type=Path, default=ROOT / "experimental_results")
    args = parser.parse_args()
    gold = gold_labels()
    for model in args.models:
        print(f"\n{model}")
        for bench, kind in BENCHMARKS.items():
            for ft_file in sorted((args.results / "fine-tuning" / bench / model).glob("*.json")):
                ft = load(ft_file)
                if not ft:
                    continue  # empty placeholder
                base_file = args.results / "baseline" / bench / model / ft_file.name
                thinking_on = "thinking_on" in ft_file.name
                ids = list(ft)
                f_right, f_unp = score(ft, ids, kind, gold, thinking_on)
                line = f"  {kind:9} {ft_file.stem:28} n={len(ids):3}  fine-tuned {f_right:3} (unparsed {f_unp})"
                if base_file.exists():
                    b_right, b_unp = score(load(base_file), ids, kind, gold, thinking_on)
                    line += f"  baseline {b_right:3} (unparsed {b_unp})"
                print(line)


if __name__ == "__main__":
    main()
