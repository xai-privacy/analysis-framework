# Question Evidence_095

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nThe defendant, charged with armed robbery of a store, denied that he was the person who had robbed the store. In presenting the state's case, the prosecutor seeks to introduce evidence that the defendant had robbed two other stores in the past year. This evidence is\n\nOptions:\nA. admissible, to prove a pertinent trait of the defendant's character and the defendant's action in conformity therewith.\nB. admissible, to prove the defendant's intent and identity.\nC. inadmissible, because character must be proved by reputation or opinion and may not be proved by specific acts.\nD. inadmissible, because its probative value is substantially outweighed by the danger of unfair prejudice.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
Can the prosecution, in its case-in-chief on an armed robbery charge, introduce evidence that the defendant robbed two other stores in the past year, when the defendant simply denies being the robber? This is a question of character and other-acts evidence under FRE 404(b) and 403.

**Step 2 – Rule**
- Under FRE 404(a) and 404(b)(1), evidence of other crimes or acts is not admissible to prove character and action in conformity with it. The prosecution cannot use propensity evidence in its case-in-chief.
- Under FRE 404(b)(2), other acts may be admitted for a non-propensity purpose, such as motive, intent, identity, absence of mistake, common plan, or knowledge. The purpose must be genuinely in issue.
- To prove identity, the other crimes must be so distinctive that they act as a "signature" (modus operandi). Merely being the same type of crime is not enough.
- Under FRE 403, relevant evidence may be excluded if its probative value is substantially outweighed by the danger of unfair prejudice.
- Where character evidence is allowed, it is proved by reputation or opinion. Specific acts are allowed only in limited circumstances, such as on cross-examination or when character is an essential element.

**Step 3 – Application**
- *Propensity:* The only apparent link between the prior robberies and this one is that the defendant is the kind of person who robs stores. That is forbidden propensity reasoning, so the evidence cannot come in under A.
- *Intent:* The defendant does not claim he lacked intent. He claims he was not the robber. Intent is not genuinely disputed, so this purpose does not justify admission.
- *Identity:* The facts show nothing distinctive about the other robberies, such as a unique method, disguise, or weapon. They were simply "robberies of stores." Without a signature, the evidence does not prove identity except through propensity.
- *Rule 403:* The probative value of the evidence for any legitimate purpose is minimal. The risk that the jury will convict because the defendant seems to be a repeat robber is high. Probative value is therefore substantially outweighed by unfair prejudice.
- *Option C's reasoning:* C misstates the rule. The evidence is not excluded merely because specific acts cannot prove character. Specific acts are admissible for non-character purposes, so the stated reason is wrong.

**Step 4 – Conclusion**
The evidence is inadmissible because it has little legitimate probative value and a substantial danger of unfair prejudice.
- A fails because propensity use is barred.
- B fails because intent is not at issue and no signature supports identity.
- C fails because it gives an incorrect rationale. Specific acts can be admitted for non-character purposes.
- D is the best available answer.

Final Answer Option: D
```
