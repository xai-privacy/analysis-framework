# Question Evidence_101

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nAt the defendant's trial for stealing an automobile, the defendant called a character witness who testified that the defendant had an excellent reputation for honesty. In rebuttal, the prosecutor calls another witness to testify that he recently saw the defendant cheat on a college examination. The prosecution witness's testimony should be\n\nOptions:\nA. admitted, because the defendant has \"opened the door\" to the prosecutor's proof of bad character evidence.\nB. admitted, because the cheating involves \"dishonesty or false statement.\"\nC. excluded, because it has no probative value on any issue in the case.\nD. excluded, because the defendant's cheating can be inquired into only on cross-examination of the defendant's witness.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether, after a criminal defendant's character witness testifies to the defendant's reputation for honesty, the prosecution may rebut by calling a separate witness to testify to a specific act of dishonesty (cheating on an exam). This is a character-evidence question under the Federal Rules of Evidence (FRE 404, 405, 608).

**Step 2 – Rule**
- Under FRE 404(a)(2)(A), an accused may offer evidence of a pertinent character trait. Once the accused does so, the prosecution may rebut it.
- Under FRE 405(a), when character is admissible, it may be proved only by reputation or opinion testimony. On cross-examination of the character witness, the court may allow inquiry into relevant specific instances of conduct. This tests the witness's knowledge and the basis of the testimony.
- Extrinsic proof of specific instances is not allowed to prove character under FRE 405(a). Specific instances are allowed on direct only when character is an essential element of a claim or defense, which is not the case here.
- FRE 608(b) allows inquiry into specific acts on cross-examination of a testifying witness about that witness's own truthfulness. It bars extrinsic evidence of those acts.
- FRE 609 permits impeachment with certain convictions, and there is no conviction here.

**Step 3 – Application**
- The defendant offered reputation testimony about honesty. Honesty is arguably a pertinent trait in a theft prosecution, so the door was opened to rebuttal. That rebuttal is limited to the methods FRE 405(a) permits.
- The prosecutor did not cross-examine the character witness with a "have you heard" question about the cheating. Instead, the prosecutor called a new witness to prove the cheating directly. That is extrinsic proof of a specific instance of conduct, which Rule 405(a) does not allow.
- The defendant did not testify, so Rule 608(b) does not apply. Even if it did, it bars extrinsic evidence. Cheating on an exam is also not a conviction under Rule 609.
- Cheating on an exam does bear on honesty, so the evidence is not wholly lacking in probative value. The problem is the method of proof, not relevance.

**Step 4 – Conclusion**
- **A** is wrong. Opening the door permits rebuttal only by reputation or opinion testimony, or by cross-examination of the character witness about specific acts. It does not permit extrinsic proof of specific acts.
- **B** is wrong. Rule 608(b) and Rule 609 do not apply because the defendant did not testify and there is no conviction. Rule 608(b) also forbids extrinsic evidence.
- **C** is wrong. Cheating bears on honesty, which is relevant to character here. The evidence is excluded because of the method of proof, not because it lacks probative value.
- **D** is correct. Specific instances of conduct may be explored only on cross-examination of the character witness, not through a separate rebuttal witness.

Final Answer Option: D
```
