# Question Evidence_217

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued for injuries arising from a car accident, claiming a back injury. At trial, she wishes to testify that prior to the accident she had never had any problems with her back. Is the plaintiff's proposed testimony admissible?\n\nOptions:\nA. No, because the plaintiff has not been qualified as an expert.\nB. No, because the plaintiff's pain could have been caused by factors arising after the accident, such as an injury at work.\nC. Yes, because it is probative evidence of the plaintiff's injury.\nD. Yes, because the testimony of parties is not subject to the lay opinion rule.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The plaintiff's testimony that she never had back problems before the accident is based on her personal knowledge (FRE 602). It is relevant because it tends to show that the back injury was caused by the accident rather than by a preexisting condition (FRE 401). It is also a statement of fact about her own experience, not an expert opinion, so it is admissible lay testimony.

Option A is wrong because no expert qualification is needed for a person to describe her own history of symptoms or lack of them.

Option B is wrong because the possibility of other causes goes to the weight of the evidence, not its admissibility. The defense can raise alternative causes on cross-examination.

Option C is correct. The testimony is probative of causation and injury, and it rests on personal knowledge.

Option D is wrong because parties are subject to the lay opinion rule (FRE 701) like any other witness. The testimony is admissible because it is factual and based on personal knowledge, not because parties are exempt from that rule.

Final Answer Option: C
```
