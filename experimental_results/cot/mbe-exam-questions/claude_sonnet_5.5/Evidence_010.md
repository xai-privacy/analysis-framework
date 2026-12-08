# Question Evidence_010

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant on a product liability claim. A friend testified for the plaintiff. On cross-examination, which of the following questions is the trial judge most likely to rule improper?\n\nOptions:\nA. \"Isn't it a fact that you are the plaintiff's close friend?\"\nB. \"Isn't it true that you are known in the community as 'Lush' because of your addiction to alcohol?\"\nC. \"Didn't you fail to report some income on your tax return last year?\"\nD. \"Weren't you convicted, seven years ago in this court, of obtaining money under false pretenses?\"\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is which cross-examination question of a friend-witness is improper under the Federal Rules of Evidence on impeachment (Rules 607, 608, 609, 611(b)). The governing area is evidence law, specifically impeachment of a witness's credibility.

**Step 2 — Rule**

- Rule 607: Any party may impeach any witness.
- Bias or interest: Evidence of a witness's bias, friendship, or relationship to a party is always relevant to credibility. Cross-examination may explore it.
- Rule 608(b): A court may allow inquiry on cross into specific instances of conduct probative of untruthfulness (character for truthfulness or untruthfulness). Extrinsic evidence is not allowed.
- Rule 609: A conviction for a crime involving dishonesty or false statement (a crimen falsi) is admissible to impeach regardless of punishment. If more than 10 years old, a special balancing test applies. A conviction within 10 years is admissible automatically.
- Impeachment on a character trait unrelated to truthfulness is improper. Alcoholism or drug addiction is generally not admissible to attack credibility. It is allowed only if it bears on the witness's capacity to perceive or recall at the time of the events.
- Rule 611(b) limits cross-examination to the subject matter of direct and to credibility.

**Step 3 — Application**

- A: The friendship question shows bias or interest. It is proper.
- B: The question asks about a reputation for alcohol addiction. It does not go to truthfulness, and there is no suggestion that the witness was intoxicated when observing the events. It is irrelevant to credibility and prejudicial. It is improper.
- C: Failing to report income on a tax return is a specific act of dishonesty, probative of untruthfulness under Rule 608(b). It is a proper cross question.
- D: A conviction for obtaining money by false pretenses is a crimen falsi. It is seven years old, which is within the 10-year limit, so it is automatically admissible under Rule 609(a)(2). It is proper.

**Step 4 — Conclusion**

Option B is the only question that does not target bias, capacity at the time of the events, or character for truthfulness. It would most likely be ruled improper. A is proper bias impeachment. C is proper under Rule 608(b). D is proper under Rule 609(a)(2).

Final Answer Option: B
```
