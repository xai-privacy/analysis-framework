# Question Evidence_165

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nAt the defendant's trial for burglary, one of the defendant's friends supported the defendant's alibi that they were fishing together at the time of the crime. On cross-examination, the friend was asked whether his statement on a credit card application that he had worked for his present employer for the last five years was false. The friend denied that the statement was false. The prosecutor then calls a witness, the manager of the company for which the friend works, to testify that although the friend had been first employed five years earlier and is now employed by the company, there had been a three-year period during which he had not been so employed. The testimony of the witness is\n\nOptions:\nA. admissible, in the judge's discretion, because the friend's credibility is a fact of major consequence to the case.\nB. admissible, as a matter of right, because the friend \"opened the door\" by his denial on cross-examination.\nC. inadmissible, because whether the friend lied in his application is a matter that cannot be proved by extrinsic evidence.\nD. inadmissible, because the misstatement by the friend could have been caused by a misunderstanding of the application form.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether the prosecutor may use extrinsic evidence, here the testimony of the friend's employer's manager, to contradict the friend's denial on cross-examination that he lied on a credit card application. The area of law is evidence, specifically impeachment of a witness's credibility under FRE 608(b) and the collateral-matter doctrine.

**Step 2 – Rule**
- A witness's credibility may be attacked by cross-examination about specific instances of conduct that are probative of untruthfulness. A false statement on a credit application qualifies. FRE 608(b) allows the inquiry in the court's discretion.
- Extrinsic evidence cannot be used to prove those specific instances. The cross-examiner is bound by the witness's answer.
- Related common-law rule: impeachment by contradiction through extrinsic evidence is allowed only on non-collateral matters. A matter is non-collateral if it is relevant to a substantive issue in the case, or fits a recognized impeachment category such as bias, prior conviction, or a prior inconsistent statement on a material point.
- Exceptions to the bar on extrinsic proof include bias, convictions under Rule 609, sensory or mental capacity, contradiction on material facts, and, in some circumstances, reputation or opinion evidence of character for truthfulness.

**Step 3 – Application**
- The cross-examination was proper. The alleged misstatement on the credit application bears on the friend's character for truthfulness, so the prosecutor could ask about it under Rule 608(b).
- The friend denied the falsity. The prosecutor now offers the manager's testimony to prove that the statement was in fact false. This is extrinsic evidence of a specific instance of conduct offered only to attack credibility.
- The friend's employment history has no bearing on whether the defendant committed burglary or on the alibi. It is collateral.
- None of the exceptions applies. The testimony does not show bias, a conviction, or a defect in capacity, and it does not contradict testimony on a material fact.
- Rule 608(b) bars the testimony, so the prosecutor must accept the friend's denial.

**Step 4 – Conclusion**
- **A is wrong.** Judicial discretion applies to allowing inquiry on cross-examination. It does not permit extrinsic proof of a specific instance of conduct, and the friend's credibility generally does not make the extrinsic evidence admissible.
- **B is wrong.** "Opening the door" does not let a party prove a collateral matter through extrinsic evidence just because the witness denied it on cross-examination.
- **C is correct.** Whether the friend lied on the application is a collateral credibility matter that cannot be proved by extrinsic evidence.
- **D is wrong.** The possibility of a misunderstanding of the form goes to weight, not admissibility. The testimony is excluded because it is extrinsic evidence on a collateral matter.

Final Answer Option: C
```
