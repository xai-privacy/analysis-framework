# Question Evidence_101

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nAt the defendant's trial for stealing an automobile, the defendant called a character witness who testified that the defendant had an excellent reputation for honesty. In rebuttal, the prosecutor calls another witness to testify that he recently saw the defendant cheat on a college examination. The prosecution witness's testimony should be\n\nOptions:\nA. admitted, because the defendant has \"opened the door\" to the prosecutor's proof of bad character evidence.\nB. admitted, because the cheating involves \"dishonesty or false statement.\"\nC. excluded, because it has no probative value on any issue in the case.\nD. excluded, because the defendant's cheating can be inquired into only on cross-examination of the defendant's witness.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic MBE question on character evidence. The defendant offered reputation testimony about his honesty, which is a pertinent trait only if it relates to the crime charged. Under FRE 404(a)(2)(A), the defendant may offer evidence of a pertinent trait of character, and the prosecution may rebut it.

The question is how the prosecution may rebut. Under FRE 405(a), where character is proved by reputation or opinion, specific instances of conduct may be inquired into only on cross-examination of the character witness ("Have you heard...?"). Extrinsic evidence of specific acts is not allowed, because character is not an element of the charge. So the prosecutor cannot call a separate witness to testify to the cheating. The prosecutor could rebut with another reputation or opinion witness, or ask the defense character witness about the cheating on cross-examination.

Option A is wrong because opening the door permits rebuttal only by reputation or opinion, not by specific acts. Option B is wrong because Rule 608(b) and Rule 609 do not permit extrinsic evidence of specific acts, and 609 applies only to convictions. Option C is wrong because the evidence does have some probative value for the character rebuttal. Honesty is also arguably not a pertinent trait for auto theft, but the call here is about the method of proof. Option D correctly states that the specific act can be inquired into only on cross-examination of the character witness.

Final Answer Option: D
```
