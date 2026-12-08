# Question Evidence_069

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nIn a tort action, a witness testified against the defendant. The defendant then called a friend to the stand, who testified that the witness had a bad reputation for veracity. The defendant then also called a second friend to testify that the witness once perpetrated a hoax on the police. The second friend's testimony is\n\nOptions:\nA. admissible, provided that the hoax involves untruthfulness.\nB. admissible, provided that the hoax resulted in conviction of the witness.\nC. inadmissible, because it is merely cumulative impeachment.\nD. inadmissible, because it is extrinsic evidence of a specific instance of misconduct.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether a defendant may impeach a witness's credibility by calling a second witness to testify to a specific instance of the witness's conduct, here a hoax on the police. This is a Federal Rules of Evidence question on impeachment by character for truthfulness (FRE 608).

**Step 2 – Rule**
- **FRE 608(a):** A witness's credibility may be attacked by reputation or opinion testimony about the witness's character for truthfulness or untruthfulness. Only the form of the testimony is limited. Reputation and opinion are allowed, and specific acts are not.
- **FRE 608(b):** Specific instances of conduct probative of truthfulness or untruthfulness may be inquired into only on cross-examination of the witness. Extrinsic evidence, such as testimony from other witnesses, is not admissible to prove them.
- **FRE 609:** A criminal conviction may be proved by extrinsic evidence, usually the record of conviction. Admissibility depends on the type of crime (a felony, or a crime involving dishonest acts or false statements) and on balancing.
- There is no rule excluding impeachment evidence merely because it is cumulative. That is a general FRE 403 concern, and it is not the controlling rule here.

**Step 3 – Application**
- The first friend's reputation testimony was proper under 608(a).
- The second friend does not give reputation or opinion testimony. The friend testifies to one specific act, the hoax on the police.
- The hoax may well bear on untruthfulness, but under 608(b) it could be raised only by questioning the witness on cross-examination. The defendant is offering it through a different witness, which is extrinsic evidence, so it is barred.
- Nothing in the facts says the hoax led to a conviction. Even if it had, a conviction would be proved by the record under Rule 609, not by a friend's testimony about the underlying act.
- The testimony is not excluded for being cumulative. It is excluded because of its form, extrinsic proof of a specific act.

**Step 4 – Conclusion**
The second friend's testimony is inadmissible extrinsic evidence of a specific instance of misconduct, so **D** is correct.

- **A** is wrong. Even if the hoax involves untruthfulness, 608(b) bars proving it by extrinsic evidence. The untruthfulness condition only allows the question on cross-examination.
- **B** is wrong. Conviction is not the test for this testimony. A conviction would be proved under Rule 609 by other means, and nothing indicates one occurred.
- **C** is wrong. Cumulativeness is not the basis for exclusion. The testimony would be barred even if no one had testified about reputation.

Final Answer Option: D
```
