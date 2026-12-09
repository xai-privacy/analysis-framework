# Question Evidence_104

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant was prosecuted for sexually abusing his 13-year-old stepdaughter. The stepdaughter testified to the defendant's conduct. On cross-examination, defense counsel asks the stepdaughter, \"Isn't it true that shortly before you complained that your stepfather abused you, he punished you for maliciously ruining some of his phonograph records?\" The question is\n\nOptions:\nA. proper, because it relates to a possible motive for the stepdaughter to falsely accuse the defendant.\nB. proper, because the stepdaughter's misconduct is relevant to her character for veracity.\nC. improper, because the incident had nothing to do with the stepdaughter's truthfulness.\nD. improper, because it falls outside the scope of direct examination.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic bias/motive impeachment question. Defense counsel is suggesting that the stepdaughter accused the defendant because he had just punished her. That goes to her motive to fabricate, which is a form of bias. Bias is always relevant, and extrinsic evidence of it is permitted.

Option A is correct on that basis.

Option B is wrong because ruining records maliciously is not an act probative of truthfulness under Rule 608(b). Vandalism says nothing about her character for veracity.

Option C is wrong because it reaches the right conclusion about truthfulness but the wrong one about propriety. The question is proper, since it goes to motive rather than truthfulness.

Option D is wrong because cross-examination extends to credibility, and bias is always within the scope of cross.

Final Answer Option: A
```
