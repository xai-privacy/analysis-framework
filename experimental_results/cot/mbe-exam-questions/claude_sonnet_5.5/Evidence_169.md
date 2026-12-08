# Question Evidence_169

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff is suing a defendant for injuries suffered in an automobile collision. At trial the plaintiff's first witness testified that, although she did not see the accident, she heard her friend say just before the crash, \"Look at the crazy way old [defendant] is driving!\" The defendant offers evidence to impeach the witness's friend by asking the witness, \"Isn't it true that [the friend] beat up [the defendant] just the day before the collision?\" The question is\n\nOptions:\nA. proper, because it tends to show possible bias of the witness's friend against the defendant.\nB. proper, because it tends to show the witness's friend's character.\nC. improper, because the witness's friend has no opportunity to explain or deny it.\nD. improper, because impeachment cannot properly be by specific instances.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether a party may impeach a hearsay declarant (the friend, whose statement came in as a present sense impression or excited utterance) by asking another witness about the declarant's prior act of beating up the defendant. The governing area is evidence: impeachment for bias, and impeachment of a hearsay declarant under FRE 806.

**Step 2 — Rule**
- Under FRE 806, when a hearsay statement is admitted, the declarant's credibility may be attacked by any evidence that would be admissible if the declarant had testified as a witness.
- Bias, interest, and motive to fabricate are always relevant to credibility. They may be shown by extrinsic evidence, and are not limited by the rule against specific-instance impeachment.
- Under FRE 608(b), specific instances of conduct may be inquired into on cross-examination only if probative of truthfulness or untruthfulness. Bias is not governed by that rule (*United States v. Abel*).
- Character evidence is not the purpose of bias impeachment.
- There is no requirement that the declarant first be given a chance to explain or deny. Under FRE 806, if the party against whom the statement was admitted calls the declarant, that party may examine him as on cross.

**Step 3 — Application**
- The friend's statement ("Look at the crazy way old [defendant] is driving!") was admitted through the plaintiff's witness, so the friend is a hearsay declarant who can be impeached under Rule 806.
- The defendant asks whether the friend beat up the defendant the day before the collision. That fact suggests the friend had hostility toward the defendant and a motive to disparage his driving. This is classic bias evidence.
- Bias is a permissible subject of impeachment, so the 608(b) limit on specific instances does not apply.
- The question is not offered to show the friend's character for violence, so B is wrong.
- The friend's lack of opportunity to explain or deny is not a bar. Rule 806 permits the impeachment without that foundation, and the friend could be called if needed. So C is wrong.
- D misstates the law because bias may be shown by specific instances. So D is wrong.

**Step 4 — Conclusion**
Option A is correct because the question seeks to show the friend's bias against the defendant, which is a proper basis for impeaching a hearsay declarant. B fails because the evidence is not offered as character evidence. C fails because no opportunity to explain or deny is required. D fails because bias is an exception to the limit on impeachment by specific instances.

Final Answer Option: A
```
