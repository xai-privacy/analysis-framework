# Question Evidence_169

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff is suing a defendant for injuries suffered in an automobile collision. At trial the plaintiff's first witness testified that, although she did not see the accident, she heard her friend say just before the crash, \"Look at the crazy way old [defendant] is driving!\" The defendant offers evidence to impeach the witness's friend by asking the witness, \"Isn't it true that [the friend] beat up [the defendant] just the day before the collision?\" The question is\n\nOptions:\nA. proper, because it tends to show possible bias of the witness's friend against the defendant.\nB. proper, because it tends to show the witness's friend's character.\nC. improper, because the witness's friend has no opportunity to explain or deny it.\nD. improper, because impeachment cannot properly be by specific instances.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The friend's statement is hearsay, offered as a present sense impression or excited utterance. Under FRE 806, when a hearsay declarant's statement is admitted, the declarant's credibility may be attacked as if the declarant had testified.

The question asks the witness whether the friend (the declarant) beat up the defendant the day before. That goes to bias or hostility toward the defendant. Bias is always a proper subject of impeachment, and extrinsic evidence of it is permitted. It is not barred as a specific-instance attack on character, because it is offered to show bias rather than character for untruthfulness.

Option B is wrong because the evidence is not offered to show character. Option C is wrong because there is no requirement that the declarant be given an opportunity to explain or deny. Rule 806 even excuses the foundation requirement for inconsistent statements. Option D is wrong because impeachment by specific instances is allowed for bias, and for character for untruthfulness on cross-examination.

Option A is correct.

Final Answer Option: A
```
