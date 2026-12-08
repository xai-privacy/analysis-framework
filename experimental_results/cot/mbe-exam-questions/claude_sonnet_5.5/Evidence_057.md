# Question Evidence_057

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nCars driven by the plaintiff and the defendant collided, and the defendant was charged with driving while intoxicated in connection with the accident. She pleaded guilty and was merely fined, although under the statute the court could have sentenced her to two years in prison. Thereafter, the plaintiff, alleging that the defendant's intoxication had caused the collision, sued the defendant for damages. At trial, the plaintiff offers the properly authenticated record of the defendant's conviction. The record should be\n\nOptions:\nA. admitted as proof of the defendant's character.\nB. admitted as proof of the defendant's intoxication.\nC. excluded, because the conviction was not the result of a trial.\nD. excluded, because it is hearsay, not within any exception.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether a civil plaintiff may offer the record of the defendant's prior guilty plea and conviction for driving while intoxicated to prove that she was intoxicated at the time of the collision. This is an evidence question involving hearsay, the exception for judgments of a previous conviction (FRE 803(22)), and character evidence.

**Step 2 — Rule**

- FRE 803(22), judgment of a previous conviction, is an exception to the hearsay rule. It covers evidence of a final judgment of conviction if:
  1. The judgment was entered after a trial or a guilty plea (not nolo contendere).
  2. The conviction was for a crime punishable by death or by imprisonment for more than one year.
  3. The evidence is admitted to prove any fact essential to the judgment.
  4. When offered by the prosecution against a defendant in a criminal case, it may not be used for anything other than impeachment, except in limited circumstances.
- A guilty plea is also admissible as a party-opponent admission (FRE 801(d)(2)), regardless of the penalty actually imposed or the seriousness of the offense. Traffic-offense guilty pleas are generally admissible as admissions, though some jurisdictions limit this.
- Character evidence (FRE 404) cannot be used to show action in conformity with a character trait in a civil case.

**Step 3 — Application**

- The plaintiff offers a properly authenticated record, so authentication is satisfied.
- Hearsay: the conviction is not excluded as hearsay. The statute allowed up to two years in prison, so the crime was punishable by more than one year. The actual fine is irrelevant, because the exception looks to the possible punishment. The plea was a guilty plea, not nolo contendere. The plea is also the defendant's own admission. So the exception applies and option D fails.
- Trial: the rule covers convictions by guilty plea as well as after trial, so option C fails.
- Purpose: the plaintiff offers the record to prove that the defendant was intoxicated, which is a fact essential to the judgment. This is a proper purpose, not a character-propensity use, so option A fails.
- Intoxication is the fact the conviction necessarily established, so the record is admissible to prove it.

**Step 4 — Conclusion**

Option B is correct. The record falls within the exception for judgments of previous conviction (and is an admission), and it is offered to prove intoxication, a fact essential to the judgment.

- A fails because the record is offered to prove intoxication, not character, and propensity use is barred.
- C fails because a guilty plea suffices; a trial is not required.
- D fails because the record fits the hearsay exception for felony-grade convictions and is also an admission.

Final Answer Option: B
```
