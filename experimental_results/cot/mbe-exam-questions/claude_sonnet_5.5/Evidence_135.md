# Question Evidence_135

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant was charged with using a forged prescription from a doctor to obtain Percodan from a drugstore on May 1. At trial, the drugstore owner identified the defendant as the customer, but the defendant testified that he had not been in the store. In rebuttal, the prosecutor calls two additional drug store owners to testify that, on May 1, a man they identified as the defendant had presented prescriptions for Percodan from a doctor at their drug stores. The additional drug store owners' testimony is\n\nOptions:\nA. admissible, to prove a pertinent trait of the defendant's character and the defendant's action in conformity therewith.\nB. admissible, to identify the man who presented the prescription at the original drugstore.\nC. inadmissible, because it proves specific acts rather than reputation or opinion.\nD. inadmissible, because other crimes may not be used to show propensity.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether a prosecutor may offer testimony from two other drugstore owners that the defendant presented Percodan prescriptions at their stores on the same day. The purpose would be to rebut the defendant's denial that he was at the original store. This is a question under the Federal Rules of Evidence, Rule 404(b), on the admissibility of other acts or crimes.

**Step 2 — Rule**

- Under FRE 404(a) and (b)(1), evidence of other crimes, wrongs, or acts is not admissible to prove a person's character and that he acted in conformity with it (propensity).
- Under FRE 404(b)(2), such evidence may be admitted for a non-propensity purpose, such as motive, opportunity, intent, preparation, plan, knowledge, identity, absence of mistake, or lack of accident.
- Identity may be shown through a common scheme or plan, or a distinctive modus operandi. The other acts must be similar enough to support the inference.
- The proponent must offer evidence sufficient for the jury to find that the defendant committed the other act (Huddleston). Rule 403 balancing also applies.
- Character may be proved by specific acts only on cross-examination or where character is an essential element (Rule 405). Neither situation is present here.

**Step 3 — Application**

- The defendant denied being in the original store, so identity is the disputed issue.
- Two other owners identified the defendant as presenting doctor's prescriptions for Percodan on the same day, May 1. The similarity in drug, method, and timing suggests a common scheme or plan, so the evidence is probative of identity.
- The evidence is not offered to show that the defendant is the kind of person who commits forgery. It is offered to show that he was the person who committed this particular act as part of a plan.
- Option A fails because it states a propensity purpose, which is forbidden.
- Option C fails because Rule 404(b) allows specific-act evidence for non-character purposes. The reputation-or-opinion limit applies only to character evidence.
- Option D fails because it overstates the rule. Other crimes may not be used to show propensity, but they may be used for other purposes, including identity.
- Option B states the non-propensity purpose of identity, and the same-day, same-drug pattern supports it.

**Step 4 — Conclusion**

The testimony is admissible under Rule 404(b) to prove identity, because the same-day, same-drug, same-method pattern shows a common scheme. Option A is wrong because it relies on propensity. Option C is wrong because the reputation-or-opinion limit applies only when character evidence is offered. Option D is wrong because it ignores the non-propensity exceptions. Option B is correct.

Final Answer Option: B
```
