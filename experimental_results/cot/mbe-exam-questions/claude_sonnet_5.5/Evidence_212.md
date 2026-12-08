# Question Evidence_212

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant was charged with the crime of defrauding the federal agency where he worked as an accountant. At trial, the court allowed the defendant to call his supervisor at the large corporation where he had previously worked, who testified about the defendant's good reputation in the community for honesty. Over objection, the defendant then sought to elicit testimony from his former supervisor that on several occasions the corporation had, without incident, entrusted him with large sums of money. Should the testimony be admitted?\n\nOptions:\nA. No, because the testimony is extrinsic evidence on a collateral matter.\nB. No, because good character cannot be proved by specific instances of conduct unless character is an essential element of the charge or defense.\nC. Yes, because it is evidence of a pertinent character trait offered by an accused.\nD. Yes, because it is relevant to whether the defendant was likely to have taken money as charged in this case.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether a criminal defendant who has offered reputation testimony of honesty may also offer testimony about specific instances of conduct (being entrusted with large sums of money without incident) to prove his good character. This is a question of character evidence under the Federal Rules of Evidence, specifically Rules 404(a)(2)(A), 405, and 608.

**Step 2 — Rule**
- Under FRE 404(a)(2)(A), an accused may offer evidence of a pertinent character trait, such as honesty in a fraud case. The prosecution may then rebut it.
- Under FRE 405(a), when character evidence is admissible, it may be proved by reputation or opinion testimony. On cross-examination, the court may allow inquiry into specific instances of conduct.
- Under FRE 405(b), specific instances of conduct may be used on direct examination only when character is an essential element of a charge, claim, or defense. Examples include defamation, negligent entrustment, and entrapment (predisposition).
- Character is not an essential element of fraud. It is circumstantial evidence of whether the defendant acted in conformity with it.
- Rule 608(b) allows specific instances only on cross-examination, only to show truthfulness or untruthfulness, and only as inquiry, not as extrinsic evidence.

**Step 3 — Application**
- Honesty is a pertinent trait in a fraud prosecution, and the accused may offer it. The reputation testimony was properly admitted.
- The new testimony is about specific instances, namely times the corporation entrusted him with money without incident. It is offered on direct examination to show he is honest, so that he probably did not commit the fraud.
- Character is not an essential element of fraud. The elements are misrepresentation, intent, and so on. Rule 405(b) therefore does not apply, and specific acts are inadmissible on direct examination.
- Option C is wrong because the pertinent trait may be proved only by reputation or opinion, not by specific acts.
- Option D is wrong because it describes propensity relevance, which is barred in this form by Rule 405.
- Option A reaches the right result for the wrong reason. The matter is not a collateral matter in the sense of impeachment. It is offered as substantive character evidence, and the rule that excludes it is Rule 405's limit on methods of proof.

**Step 4 — Conclusion**
The testimony is inadmissible because specific instances of conduct cannot be used to prove good character on direct examination unless character is an essential element of the charge or defense, and it is not here. Option B states this rule exactly. Option A mischaracterizes the ground. Options C and D ignore the Rule 405 limit on the method of proof.

Final Answer Option: B
```
