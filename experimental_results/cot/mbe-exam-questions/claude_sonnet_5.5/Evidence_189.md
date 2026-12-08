# Question Evidence_189

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nThe defendant, a young doctor, is charged with falsely claiming deductions on her federal income tax return. At trial, a witness testified for the defendant that she has a reputation in the community for complete honesty. After a sidebar conference at which the prosecutor gave the judge a record showing that the defendant's medical school had disciplined her for altering her transcript, the prosecutor proposes to ask the witness on cross-examination: \"Have you ever heard that the defendant falsified her medical school transcript?\" Is the prosecutor's question proper?\n\nOptions:\nA. No, because it calls for hearsay not within any exception.\nB. No, because its minimal relevance on the issue of income tax fraud is substantially outweighed by the danger of unfair prejudice.\nC. Yes, because an affirmative answer will be probative of the defendant's bad character for honesty and, therefore, her guilt.\nD. Yes, because an affirmative answer will impeach the witness's credibility.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The issue is whether, under the Federal Rules of Evidence, a prosecutor may ask a defendant's reputation witness on cross-examination, "Have you ever heard that the defendant falsified her medical school transcript?" The prosecutor asks this after showing the judge a record of the discipline. The governing area is evidence: character evidence, and cross-examination of character witnesses.

**Step 2 – Rule**
- Under FRE 404(a)(2)(A) and 405(a), a criminal defendant may offer reputation or opinion testimony about a pertinent trait, here honesty. This opens the door to rebuttal.
- On cross-examination of a character witness, the court may allow inquiry into relevant specific instances of the defendant's conduct (FRE 405(a)). The usual form is "Have you heard…?" for a reputation witness, or "Did you know…?" for an opinion witness.
- Requirements: (1) the prosecutor has a good-faith basis that the incident occurred, (2) the incident is relevant to the trait testified about, and (3) FRE 403 is not violated.
- The question is not offered for its truth, so it is not hearsay. It tests the witness's knowledge and the soundness of the witness's assessment, which goes to the weight and credibility of the character testimony. It is not substantive proof that the defendant committed the charged act. The jury is told to consider it only for that limited purpose.
- Extrinsic evidence of the incident is not allowed. The prosecutor is bound by the witness's answer.

**Step 3 – Application**
- Good-faith basis: The prosecutor showed the judge a disciplinary record of the transcript alteration at the sidebar, so this is satisfied.
- Relevance to the trait: Falsifying a transcript bears directly on honesty, the trait the witness vouched for, and honesty is pertinent to tax fraud. This is satisfied.
- Hearsay: The question does not assert the truth of the rumor. It asks only whether the witness heard it, so it is not hearsay.
- Purpose: If the witness has heard the rumor and still says the defendant's reputation is one of complete honesty, the testimony is less credible. If the witness has not heard it, the reputation testimony is undermined because the witness may not know the community's view well. Either way, the question tests the witness's credibility and the weight of the testimony. It does not prove that the defendant is dishonest and therefore guilty.
- Rule 403: The incident is pertinent to honesty, and a limiting instruction can reduce the risk of prejudice. This is the kind of inquiry Rule 405(a) expressly allows, so the prejudice does not substantially outweigh the probative value.

**Step 4 – Conclusion**
- **A is wrong.** The question is not offered for its truth, and it tests the witness's knowledge, so there is no hearsay problem.
- **B is wrong.** The incident is relevant to honesty, a trait pertinent to tax fraud, and Rule 405(a) permits such inquiry, so Rule 403 is not violated.
- **C is wrong.** Although the question is proper, an affirmative answer is not substantive evidence of the defendant's bad character or guilt. It is used only to impeach the witness's testimony.
- **D is correct.** The question is proper because an affirmative answer, or even the question itself, tests the witness's credibility and the weight of the character testimony.

Final Answer Option: D
```
