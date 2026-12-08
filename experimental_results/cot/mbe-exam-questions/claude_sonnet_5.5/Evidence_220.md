# Question Evidence_220

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant is on trial for bank robbery. Evidence at the trial has included testimony by a bank teller who was present during the robbery. The teller testified for the prosecution after having refreshed her memory by looking at an FBI agent's investigative report that was created shortly after the robbery. The defendant has asked to examine the report. How should the court respond?\n\nOptions:\nA. The court may allow the examination if the report was used by the teller to refresh her memory before testifying, and must allow it if she used it during her testimony.\nB. The court must allow the examination, but only to the extent that the report contains the teller's own statement to the FBI agent.\nC. The court should not allow the examination, unless the report was used by the teller to refresh her memory while on the witness stand.\nD. The court should not allow the examination, because the report was not shown to have been read and approved by the teller while the matter was fresh in her mind.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether a defendant may inspect a writing, here an FBI agent's investigative report, that a prosecution witness used to refresh her memory before she testified. The governing area is the law of evidence, specifically Federal Rule of Evidence 612 (writing used to refresh a witness's memory).

**Step 2 — Rule**
- Rule 612 applies to any writing used to refresh a witness's memory. The writing need not be the witness's own statement, and it need not be admissible.
- If the witness uses the writing *while testifying*, the adverse party is entitled to have it produced, to inspect it, to cross-examine on it, and to introduce the portions related to the testimony. Production is mandatory.
- If the witness used the writing *before testifying*, the same rights apply only if the court decides that justice requires them. Production is discretionary.
- Exceptions: the court examines the writing in camera and excises unrelated matter. Privilege and statutory protections, such as the Jencks Act, may also apply.
- The "read and approved while fresh" requirement belongs to the recorded recollection exception under Rule 803(5) and the past-recollection doctrine. It does not apply to refreshing recollection.

**Step 3 — Application**
- The teller used the FBI report to refresh her memory before testifying. Rule 612 therefore applies, even though the report is the agent's writing and not her own statement.
- Because the use was before testifying, production is discretionary. The court may allow the examination if justice requires it.
- If she had used the report on the stand, production would be mandatory.
- Whether she read and approved the report while the matter was fresh is irrelevant to refreshing recollection.

**Step 4 — Conclusion**
- **A is correct.** It states the Rule 612 structure exactly: discretionary for pre-testimony use, mandatory for use during testimony.
- **B fails.** Rule 612 is not limited to the witness's own statements, and pre-testimony production is not mandatory.
- **C fails.** It treats on-the-stand use as the only trigger, but the court may also allow examination after pre-testimony use.
- **D fails.** It imports the foundation for recorded recollection (Rule 803(5)), which is not required for refreshing recollection.

Final Answer Option: A
```
