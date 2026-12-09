# Question Evidence_064

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for battery. At trial, the plaintiff's witness testified that the defendant had made an unprovoked attack on the plaintiff. On cross-examination, the defendant asks the witness about a false claim that the witness had once filed on an insurance policy. The question is\n\nOptions:\nA. proper, because the conduct involved untruthfulness.\nB. proper provided that the conduct resulted in conviction of the witness.\nC. improper, because the impeachment involved a specific instance of misconduct.\nD. improper, because the claim form would be the best evidence.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic MBE evidence question on impeachment by specific instances of conduct. Under FRE 608(b), a court may allow specific instances of a witness's conduct to be inquired into on cross-examination if they are probative of the witness's character for truthfulness or untruthfulness. Filing a false insurance claim is an act of dishonesty, so it is probative of untruthfulness. The cross-examiner is limited to asking about it and cannot introduce extrinsic evidence.

Option A is correct because the conduct involved untruthfulness, which makes it a proper subject of cross-examination.

Option B is wrong because a conviction is not required under Rule 608(b). Conviction matters only under Rule 609.

Option C is wrong because specific instances are allowed on cross-examination when they bear on truthfulness.

Option D is wrong because the best evidence rule does not apply. The question asks about the witness's conduct, not the contents of a document, and the witness is not being asked to prove what the form says.

Final Answer Option: A
```
