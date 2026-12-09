# Question Evidence_016

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant is tried for armed robbery of a bank. On cross-examination of the defendant, the prosecutor asks him whether he was convicted of tax fraud the previous year. The question is\n\nOptions:\nA. proper to show that the defendant is inclined to lie.\nB. proper to show that the defendant is inclined to steal money.\nC. improper, because the conviction has insufficient similarity to the crime charged.\nD. improper, because the probative value of evidence is outweighed by the danger of unfair prejudice.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This question turns on FRE 609 (impeachment by prior conviction). Tax fraud is a crime involving dishonest acts or false statements (crimen falsi), so under Rule 609(a)(2) it is automatically admissible to impeach the defendant's credibility, regardless of whether it was a felony or misdemeanor. The court has no discretion to exclude it under Rule 403 balancing. It is also recent (the previous year), well within the 10-year limit.

Option A fits: the conviction is admissible because tax fraud involves dishonesty, which bears on truthfulness.

Option B is wrong because propensity to steal is a forbidden character inference under Rule 404(b). Impeachment by conviction is limited to credibility.

Option C is wrong because similarity is not a requirement. Greater similarity actually raises the prejudice concern under 609(a)(1), and that rule doesn't apply here.

Option D is wrong because Rule 609(a)(2) convictions are admitted without balancing; the 609(a)(1) balancing test for the defendant applies only to non-crimen falsi felonies.

The question is proper because the conviction shows a tendency toward untruthfulness.

Final Answer Option: A
```
