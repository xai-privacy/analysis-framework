# Question Evidence_170

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant was charged with attempted murder of a victim in a sniping incident in which the defendant allegedly shot at the victim from ambush as the victim drove his car along an expressway. The prosecutor offers evidence that seven years earlier the defendant had fired a shotgun into a woman's house and that the defendant had once pointed a handgun at another driver while driving on the street. This evidence should be\n\nOptions:\nA. excluded, because such evidence can be elicited only during cross-examination.\nB. excluded, because it is improper character evidence.\nC. admitted as evidence of the defendant's propensity toward violence.\nD. admitted as relevant evidence of the defendant's identity, plan, or motive.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether the prosecution may introduce the defendant's prior bad acts (firing a shotgun into a woman's house seven years earlier, and once pointing a handgun at another driver) to prove he committed the charged sniping attempt. The governing area is the law of evidence, specifically character evidence and other-acts evidence under FRE 404(b).

**Step 2 — Rule**

- Under FRE 404(a) and (b), evidence of other crimes, wrongs, or acts is inadmissible to prove a person's character in order to show that he acted in conformity with it on a particular occasion. This is the propensity ban.
- Under FRE 404(b)(2), such evidence may be admitted for a non-propensity purpose, such as motive, opportunity, intent, preparation, plan, knowledge, identity, or absence of mistake.
- To prove identity through other acts, the prior acts must be so distinctive or similar to the charged crime that they act as a "signature." To prove plan, the acts must be part of a common scheme. To prove motive, the acts must show a reason for attacking this particular victim.
- The prosecution can offer this evidence in its case-in-chief. It need not wait for cross-examination.
- The evidence must also survive FRE 403 balancing.

**Step 3 — Application**

- The prior incidents are a shotgun fired into a house and a handgun pointed at a driver. The charged crime is a sniping from ambush at a driver on an expressway.
- The acts are not distinctive enough to be a signature, so they do not prove identity. Many people who commit violent acts use firearms.
- The prior acts involved different victims and different circumstances. Nothing connects them to the present victim or to a common scheme, so they do not show plan or motive.
- The only inference the evidence supports is that the defendant is a violent, gun-prone person and therefore probably committed this shooting. That is forbidden propensity reasoning.
- The acts are also remote (seven years earlier) and dissimilar, so their probative value is low and the risk of unfair prejudice is high under Rule 403.
- The "cross-examination only" limitation is not the governing rule. The prosecution may offer proper other-acts evidence in its case-in-chief, and the problem here is the purpose for which the evidence is offered.

**Step 4 — Conclusion**

The evidence is offered only to show propensity, so it is improper character evidence and should be excluded. **B** is correct.

- **A** is wrong because other-acts evidence is not limited to cross-examination. The defect is the propensity purpose, not the timing.
- **C** is wrong because propensity is exactly the purpose Rule 404 prohibits.
- **D** is wrong because the prior acts are too dissimilar and unconnected to establish identity, plan, or motive.

Final Answer Option: B
```
