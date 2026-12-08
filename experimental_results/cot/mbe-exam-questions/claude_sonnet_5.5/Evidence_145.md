# Question Evidence_145

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant for breach of a commercial contract in which the defendant had agreed to sell the plaintiff all of the plaintiff's requirements for widgets. The plaintiff called an expert witness to testify as to damages. The defendant seeks to show that the expert witness had provided false testimony as a witness in his own divorce proceedings. This evidence should be\n\nOptions:\nA. admitted only if elicited from the expert witness on cross-examination.\nB. admitted only if the false testimony is established by clear and convincing extrinsic evidence.\nC. excluded, because it is impeachment on a collateral issue.\nD. excluded, because it is improper character evidence.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether the defendant may impeach the plaintiff's expert witness with a prior specific instance of conduct, false testimony given in the expert's own divorce proceeding, and if so, how. This is a credibility-impeachment question under the Federal Rules of Evidence, specifically FRE 608(b).

**Step 2 — Rule**
- FRE 608(b) allows a court to permit inquiry on cross-examination into specific instances of a witness's conduct if they are probative of the witness's character for truthfulness or untruthfulness.
- Extrinsic evidence cannot be used to prove those specific instances. The cross-examiner is stuck with the witness's answer.
- The inquiry must be made in good faith, and the court retains discretion under FRE 403.
- The general ban on character evidence (FRE 404) does not apply here, because 608(b) is a specific exception for truthfulness.
- The "collateral matter" doctrine bars extrinsic proof of collateral matters. It does not bar questioning the witness on cross about them.
- Extrinsic evidence is allowed for certain other impeachment methods, such as bias, contradiction on a material point, and convictions under Rule 609. None of these is at issue here.

**Step 3 — Application**
- Lying under oath in a divorce proceeding is a specific instance of conduct that bears directly on truthfulness, so it falls within 608(b).
- The expert's testimony on damages is central to the case, so his credibility matters.
- The defendant may ask the expert about the false testimony on cross-examination.
- If the expert denies it, the defendant cannot call other witnesses or introduce transcripts to prove it, because 608(b) bars extrinsic evidence.
- The evidence is not barred as improper character evidence, because 608(b) expressly permits it.
- The evidence does not have to be excluded outright as collateral. Only extrinsic proof is barred.
- No clear-and-convincing extrinsic-proof standard applies, because extrinsic proof is not allowed at all.

**Step 4 — Conclusion**
- **A is correct.** The evidence is admissible only through questioning of the expert on cross-examination.
- **B is wrong.** Extrinsic evidence is prohibited under 608(b), and no clear-and-convincing standard governs.
- **C is wrong.** The collateral-issue rule bars extrinsic proof, but it does not bar cross-examination on the subject.
- **D is wrong.** Rule 608(b) is a specific exception to the character-evidence prohibition for truthfulness.

Final Answer Option: A
```
