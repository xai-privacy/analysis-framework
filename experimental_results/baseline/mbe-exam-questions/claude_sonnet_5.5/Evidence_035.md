# Question Evidence_035

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for injuries the plaintiff received in an automobile accident. The plaintiff claims the defendant was negligent in (a) exceeding the posted speed limit of 35 m.p.h., (b) failing to keep a lookout, and (c) crossing the center line. A bystander, the plaintiff's eyewitness, testified on cross-examination that the defendant was wearing a green sweater at the time of the accident. The defendant's counsel calls another witness to testify that the defendant's sweater was blue. The defendant's witness' testimony is\n\nOptions:\nA. admissible as substantive evidence of a material fact.\nB. admissible as bearing on the bystander's truthfulness and veracity.\nC. inadmissible, because it has no bearing on the capacity of the bystander to observe.\nD. inadmissible, because it is extrinsic evidence of a collateral matter.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic collateral matter question. The color of the defendant's sweater has no relevance to any issue in the case, which concerns negligence through speeding, lookout, and crossing the center line. The only use of the contradicting testimony would be to impeach the bystander by contradiction. The bystander's testimony about the sweater came out on cross-examination, so it was elicited by the defense itself. Extrinsic evidence to contradict a witness is not allowed on a collateral matter, meaning one that could not be shown independently of the contradiction.

- **A** is wrong because the sweater color is not a material fact.
- **B** is wrong because, although it would contradict the bystander, extrinsic evidence cannot be used to impeach on a collateral matter.
- **C** reaches the right result but for the wrong reason. The better ground for exclusion is the collateral-matter rule, not a lack of bearing on capacity to observe.
- **D** is correct: the testimony is extrinsic evidence on a collateral matter.

Final Answer Option: D
```
