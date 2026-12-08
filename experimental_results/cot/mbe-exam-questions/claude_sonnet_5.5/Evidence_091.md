# Question Evidence_091

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant is on trial for the brutal murder of a victim. The defendant's first witness testified that, in her opinion, the defendant is a peaceful and nonviolent person. The prosecution does not cross-examine the witness, who is then excused from further attendance. Which one of the following is INADMISSIBLE during the prosecution's rebuttal?\n\nOptions:\nA. Testimony by the witness's former employer that the witness submitted a series of false expense vouchers two years ago.\nB. Testimony by a police officer that the defendant has a long-standing reputation in the community as having a violent temper.\nC. Testimony by a neighbor that the witness has a long-standing reputation in the community as an untruthful person.\nD. Testimony by the defendant's former cell mate that he overheard the witness offer to provide favorable testimony if the defendant would pay her $5,000.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is which item of prosecution rebuttal evidence is inadmissible after a defense character witness gave opinion testimony that the defendant is peaceful. The governing area is the law of evidence: character evidence, impeachment of witnesses, and extrinsic evidence.

**Step 2 – Rule**
- **Character of the accused (FRE 404(a)(2)(A), 405(a)).** The accused may offer evidence of a pertinent trait, such as peacefulness, through reputation or opinion testimony. Once he does, the prosecution may rebut with reputation or opinion evidence of the same trait.
- **Character for truthfulness (FRE 608(a)).** A witness's credibility may be attacked with reputation or opinion testimony that the witness has a bad character for truthfulness.
- **Specific instances of conduct (FRE 608(b)).** A witness may be asked about specific acts probative of untruthfulness on cross-examination, but extrinsic evidence of those acts is not admissible to prove them.
- **Bias or interest.** Bias, motive to lie, and corruption may always be proved by extrinsic evidence. They are never collateral.

**Step 3 – Application**
- **A.** The former employer would testify that the witness submitted false expense vouchers. This is a specific instance of untruthful conduct offered only to attack credibility. The prosecution did not even ask the witness about it on cross-examination, and Rule 608(b) bars proving it by extrinsic testimony from a third party. It is not a conviction, so Rule 609 does not apply. It is **inadmissible**.
- **B.** The defendant put his peacefulness at issue. Reputation testimony that he has a violent temper rebuts that trait directly under Rule 404(a)(2)(A). It is **admissible**. The police officer's occupation does not matter, provided he is testifying to community reputation.
- **C.** Reputation testimony that the witness is untruthful is expressly permitted by Rule 608(a). It is **admissible**.
- **D.** The cell mate's testimony that the witness offered favorable testimony for $5,000 shows bias and corruption. Extrinsic evidence of bias is always permitted. It is **admissible**.

**Step 4 – Conclusion**
Options B, C, and D each fit an established route for admissibility: rebuttal of character evidence, reputation for untruthfulness, and bias. Only Option A offers extrinsic proof of a specific act of misconduct solely to impeach credibility, which Rule 608(b) forbids.

Final Answer Option: A
```
