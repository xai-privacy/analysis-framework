# Question Evidence_104

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant was prosecuted for sexually abusing his 13-year-old stepdaughter. The stepdaughter testified to the defendant's conduct. On cross-examination, defense counsel asks the stepdaughter, \"Isn't it true that shortly before you complained that your stepfather abused you, he punished you for maliciously ruining some of his phonograph records?\" The question is\n\nOptions:\nA. proper, because it relates to a possible motive for the stepdaughter to falsely accuse the defendant.\nB. proper, because the stepdaughter's misconduct is relevant to her character for veracity.\nC. improper, because the incident had nothing to do with the stepdaughter's truthfulness.\nD. improper, because it falls outside the scope of direct examination.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether defense counsel may ask a prosecution witness on cross-examination about the defendant's recent punishment of her for destroying his records. This is a question of evidence law: the scope of cross-examination and impeachment by showing bias or motive to fabricate.

**Step 2 — Rule**

- Relevant evidence has any tendency to make a fact of consequence more or less probable (FRE 401). It is admissible unless another rule excludes it (FRE 402).
- A witness's bias, interest, or motive to fabricate is always relevant to credibility. It may be shown by cross-examination or extrinsic evidence, and it is never a collateral matter.
- Under FRE 611(b), cross-examination extends to the subject matter of the direct examination and to matters affecting credibility. Bias and motive are matters affecting credibility, so they are within the scope.
- Under FRE 608(b), specific instances of conduct may be inquired into on cross if probative of the witness's character for truthfulness or untruthfulness. This rule is distinct from impeachment for bias.
- FRE 403 permits the court to exclude evidence whose probative value is substantially outweighed by unfair prejudice, confusion, or waste of time.

**Step 3 — Application**

- The question does not seek to show the stepdaughter's character for untruthfulness. Maliciously ruining records is not probative of lying, so FRE 608(b) does not support the question (B fails).
- The question seeks to show that the stepdaughter had a reason to retaliate. She was punished by the defendant shortly before she accused him, which suggests a motive to fabricate the accusation. This is relevant bias evidence.
- Bias is a matter affecting credibility, so the question is within the scope of proper cross-examination. The fact that it goes beyond the subject of the direct does not make it improper (D fails).
- Option C is wrong because truthfulness is not the only basis for impeachment. Motive is an independent basis.
- Nothing suggests a FRE 403 problem. The inquiry is brief and directly probative.

**Step 4 — Conclusion**

The question is proper because it explores a possible motive for the stepdaughter to fabricate the charge, which is classic bias impeachment. This makes A correct.

- B is wrong because the misconduct (ruining records) does not bear on truthfulness. The reasoning it offers is incorrect even though the question is proper.
- C reaches the wrong result by ignoring the motive theory.
- D misstates the scope rule, because cross-examination may cover credibility matters, including bias.

Final Answer Option: A
```
