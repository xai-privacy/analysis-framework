# Question Evidence_196

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant's house was destroyed by fire and she was charged with arson. To prove that the defendant had a motive to burn down her house, the government offered evidence that the defendant had fully insured the house and its contents. Should the court admit this evidence?\n\nOptions:\nA. No, because the probative value of the evidence of insurance upon the issue of whether the defendant intentionally burned her house down is substantially outweighed by the dangers of unfair prejudice and confusion of the jury.\nB. No, because evidence of insurance is not admissible upon the issue of whether the insured acted wrongfully.\nC. Yes, because evidence of insurance on the house has a tendency to show that the defendant had a motive to burn down the house.\nD. Yes, because any conduct of a party to the case is admissible when offered against the party.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a question about relevance and the insurance rule in the Federal Rules of Evidence.

Rule 411 bars evidence of liability insurance when it is offered to show whether a person acted negligently or wrongfully. That rule covers liability insurance, meaning coverage against claims by third parties. Here the insurance is first-party fire insurance on the defendant's own property. Rule 411 therefore does not apply, and the evidence is offered for motive, a permissible purpose that Rule 411 itself would allow even for liability insurance.

Evidence that the defendant fully insured the house tends to show a financial motive to burn it, so it is relevant. The Rule 403 balancing in option A is not a strong basis for exclusion. The evidence is quite probative, and it is not unfairly prejudicial in the sense Rule 403 addresses. A court would not exclude it on that ground.

Option B misstates the rule. It would apply only to liability insurance, and even then it is not an absolute bar.

Option D is wrong because not every act of a party is admissible. The statement is overbroad, since evidence must still be relevant and pass other rules. Insurance coverage is also not really "conduct" in the sense of a party admission.

Option C correctly identifies the basis for admission: the evidence is relevant to motive.

Final Answer Option: C
```
