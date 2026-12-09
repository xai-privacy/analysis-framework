# Question Evidence_069

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nIn a tort action, a witness testified against the defendant. The defendant then called a friend to the stand, who testified that the witness had a bad reputation for veracity. The defendant then also called a second friend to testify that the witness once perpetrated a hoax on the police. The second friend's testimony is\n\nOptions:\nA. admissible, provided that the hoax involves untruthfulness.\nB. admissible, provided that the hoax resulted in conviction of the witness.\nC. inadmissible, because it is merely cumulative impeachment.\nD. inadmissible, because it is extrinsic evidence of a specific instance of misconduct.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
Under FRE 608(b), specific instances of a witness's conduct may not be proved by extrinsic evidence to attack character for truthfulness. They can only be inquired into on cross-examination of the witness. Here the defendant calls a second friend to testify about a hoax on the police. That is extrinsic evidence of a specific instance of conduct, offered to show untruthfulness.

Option A says the testimony is admissible if the hoax involves untruthfulness. That misstates the rule, because even conduct probative of untruthfulness cannot be proved by extrinsic evidence. It could only be asked about on cross-examination.

Option B is wrong because a conviction is governed by Rule 609, which allows proof by public record, not by a friend's testimony. Also, a hoax on the police would not necessarily result in a conviction, and the question does not suggest that one occurred.

Option C is wrong because cumulative evidence is not the ground for exclusion. Reputation testimony and specific-act evidence are different types of evidence, and the bar is the rule against extrinsic evidence.

Option D correctly states the ground for exclusion.

Final Answer Option: D
```
