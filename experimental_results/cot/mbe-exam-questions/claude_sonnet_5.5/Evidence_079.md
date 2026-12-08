# Question Evidence_079

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nParmott sued Dexter in an automobile collision case. At trial, Parmott wishes to show by extrinsic evidence that Wade, Dexter's primary witness, is Dexter's partner in a gambling operation. This evidence is\n\nOptions:\nA. admissible as evidence of Wade's character.\nB. admissible as evidence of Wade's possible bias in favor of Dexter.\nC. inadmissible, because criminal conduct can be shown only by admission or record of conviction.\nD. inadmissible, because bias must be shown on cross-examination and not by extrinsic evidence.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether Parmott may use extrinsic evidence that Wade is Dexter's partner in a gambling operation to impeach Wade, who is Dexter's primary witness. The governing area is the law of evidence, specifically impeachment of a witness by showing bias, and the limits on character evidence and extrinsic evidence.

**Step 2 — Rule**

- Bias, interest, prejudice, or motive to testify falsely is never a collateral matter. A witness may be impeached with it on cross-examination, and extrinsic evidence is admissible to prove it (United States v. Abel). Under the usual foundation practice, the witness is first given a chance to admit or deny the facts. Under FRE 613(b), the witness must be given an opportunity to explain or deny.
- Evidence relevant to bias is not barred by FRE 404 or 608, because it is offered to show motive and not character.
- FRE 608(b) bars extrinsic evidence of specific instances of conduct offered to attack character for truthfulness. FRE 609 allows proof of certain convictions. Neither is the vehicle here.
- FRE 404(a) bars character evidence offered to show action in conformity. The criminal-conduct limitation in option C is not a rule of evidence.

**Step 3 — Application**

- Parmott is not offering the partnership to show that Wade is a bad person or has a character trait for untruthfulness. He is offering it to show a business relationship and a shared financial interest with Dexter, which gives Wade a motive to shade his testimony in Dexter's favor. That is classic bias impeachment.
- Because bias is not collateral, extrinsic evidence such as other witnesses or documents proving the partnership is permitted. The cross-examination-only limit of option D applies to collateral matters and to FRE 608(b) specific-act impeachment, not to bias.
- Option C misstates the law. Criminal conduct may be shown by other means when it is relevant for a purpose other than character, and here it is relevant to bias.
- Option A fails because the evidence is not offered, and would not be admissible, as character evidence.
- The partnership might raise unfair prejudice concerns under FRE 403 because of the gambling label. That point does not change the general admissibility of the bias evidence, and the question asks about the basic rule.

**Step 4 — Conclusion**

Option B is correct because the partnership shows Wade's possible bias in favor of Dexter, and extrinsic evidence is admissible to prove bias.

- A fails because the evidence is not admissible as character evidence.
- C fails because there is no rule limiting proof of criminal conduct to admissions or convictions when the evidence is offered for bias.
- D fails because extrinsic evidence is allowed to prove bias.

Final Answer Option: B
```
