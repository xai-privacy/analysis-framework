# Question Evidence_057

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nCars driven by the plaintiff and the defendant collided, and the defendant was charged with driving while intoxicated in connection with the accident. She pleaded guilty and was merely fined, although under the statute the court could have sentenced her to two years in prison. Thereafter, the plaintiff, alleging that the defendant's intoxication had caused the collision, sued the defendant for damages. At trial, the plaintiff offers the properly authenticated record of the defendant's conviction. The record should be\n\nOptions:\nA. admitted as proof of the defendant's character.\nB. admitted as proof of the defendant's intoxication.\nC. excluded, because the conviction was not the result of a trial.\nD. excluded, because it is hearsay, not within any exception.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
Under FRE 803(22), a judgment of conviction after a guilty plea is admissible to prove any fact essential to the judgment, provided the crime was punishable by death or imprisonment for more than one year. Here the statute allowed up to two years in prison, so the felony-grade requirement is met even though the defendant was only fined. Intoxication was an essential element of the DWI offense, so the conviction is admissible as proof of intoxication.

Option A is wrong because the record is offered to prove the defendant's conduct on this occasion, not her character. Using it to show she is generally a bad driver would be improper propensity use.

Option C is wrong because 803(22) covers judgments entered after a guilty plea as well as after trial. It requires only a judgment of conviction, not a trial.

Option D is wrong because the record falls within the 803(22) exception to the hearsay rule.

Final Answer Option: B
```
