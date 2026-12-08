# Question Evidence_211

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant, alleging that she was seriously injured when the defendant ran a red light and struck her while she was walking in a crosswalk. During the defendant's case, a witness testified that the plaintiff had told him that she was \"barely touched\" by the defendant's car. On cross-examination, should the court allow the plaintiff to elicit from the witness the fact that he is an adjuster for the defendant's insurance company?\n\nOptions:\nA. No, because testimony about liability insurance is barred by the rules of evidence.\nB. No, because the reference to insurance raises a collateral issue.\nC. Yes, for both substantive and impeachment purposes.\nD. Yes, for impeachment purposes only.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether, under the Federal Rules of Evidence, the plaintiff may cross-examine a defense witness about his employment as an adjuster for the defendant's insurer. The area of law is evidence: relevance, the limits on evidence of liability insurance (FRE 411), and impeachment for bias.

**Step 2 — Rule**
- FRE 411 bars evidence that a person did or did not carry liability insurance when offered to prove negligence or other wrongful conduct. The court may admit such evidence for another purpose, such as proving agency, ownership, control, or **witness bias or prejudice**.
- A witness's bias or interest is never a collateral matter. It may be shown by cross-examination or extrinsic evidence.
- A party's own statement (the plaintiff's "barely touched" remark) offered against her is a party-opponent admission and is not hearsay. It is admissible substantively.
- Evidence admitted for a limited purpose is admissible only for that purpose, and the court gives a limiting instruction on request (FRE 105).

**Step 3 — Application**
- The witness testified to the plaintiff's statement that she was "barely touched." His employment by the defendant's insurer gives him a financial motive to favor the defendant, which is classic bias.
- Rule 411 does not bar the evidence, because it is offered to show bias and not to prove that the defendant was negligent.
- Bias is not a collateral issue, so the cross-examination is proper.
- The fact of insurance employment has no substantive relevance to the accident, namely whether the defendant ran the light or how severe the injury was. It is relevant only to credibility. The plaintiff's statement itself is substantive evidence, but the adjuster fact is not.
- The adjuster fact is therefore admissible for impeachment only, and the court should give a limiting instruction if asked.

**Step 4 — Conclusion**
- **A** is wrong because Rule 411 does not bar insurance evidence offered for a purpose other than proving negligence, and bias is one such purpose.
- **B** is wrong because bias is never a collateral matter.
- **C** is wrong because the adjuster fact is not admissible substantively. It shows only bias.
- **D** is correct because the evidence is admissible to impeach the witness for bias and for no other purpose.

Final Answer Option: D
```
