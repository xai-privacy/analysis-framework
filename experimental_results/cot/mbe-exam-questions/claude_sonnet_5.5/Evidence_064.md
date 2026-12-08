# Question Evidence_064

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant for battery. At trial, the plaintiff's witness testified that the defendant had made an unprovoked attack on the plaintiff. On cross-examination, the defendant asks the witness about a false claim that the witness had once filed on an insurance policy. The question is\n\nOptions:\nA. proper, because the conduct involved untruthfulness.\nB. proper provided that the conduct resulted in conviction of the witness.\nC. improper, because the impeachment involved a specific instance of misconduct.\nD. improper, because the claim form would be the best evidence.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

On cross-examination, may a party ask a witness about a prior specific act of misconduct, here a false insurance claim, to attack the witness's credibility? This is an Evidence question on impeachment by specific instances of conduct (FRE 608(b)).

**Step 2 — Rule**

- FRE 608(b) allows a court to permit inquiry on cross-examination into specific instances of a witness's conduct if they are probative of the witness's character for truthfulness or untruthfulness.
- Extrinsic evidence is not admissible to prove those acts. The cross-examiner is bound by the witness's answer.
- No conviction is required. Conviction-based impeachment is a separate route under FRE 609.
- The inquiry must be made in good faith, and the court has discretion under FRE 403.
- The best evidence rule (FRE 1002) applies when a writing is offered to prove its content. It does not bar asking a witness about underlying conduct.

**Step 3 — Application**

- Filing a false insurance claim is fraud or dishonesty, so it is probative of untruthfulness. This satisfies the 608(b) requirement.
- The question is asked on cross-examination of a witness, which is the proper setting.
- The defendant is only asking questions, not offering extrinsic proof, so the bar on extrinsic evidence is not triggered.
- No conviction is required, so the conviction condition in Option B is irrelevant.
- The question asks about the witness's conduct, not about the content of the claim form, so the best evidence rule does not apply.

**Step 4 — Conclusion**

- **A** is correct. The conduct involved untruthfulness, so it is a proper subject of cross-examination under 608(b).
- **B** is wrong because conviction is not required. It is a 609 requirement, and 608(b) covers acts without conviction.
- **C** is wrong because specific instances of misconduct are permitted on cross-examination when they bear on truthfulness. Only extrinsic proof is barred.
- **D** is wrong because the best evidence rule applies to proving a writing's contents, not to asking about conduct.

Final Answer Option: A
```
