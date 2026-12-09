# Question Evidence_012

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nThe prosecution, in its case in chief, offers evidence that when the defendant was arrested one day after the crime, he had a quantity of heroin and a hypodermic needle in his possession. This evidence should be\n\nOptions:\nA. admitted to prove the defendant's motive to commit the crime.\nB. admitted to prove the defendant's propensity to commit crimes.\nC. excluded, because its probative value is substantially outweighed by the danger of unfair prejudice.\nD. excluded, because such evidence may be offered only to rebut evidence of good character offered by the defendant.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The question gives no facts about the crime, so this answer assumes the usual version of this problem, in which the charged crime is one committed for money, such as robbery or burglary.

**Option B** is wrong. Evidence offered only to show that the defendant is the kind of person who commits crimes is barred by FRE 404(b).

**Option D** is wrong. The prosecution may not use character evidence in its case in chief, but that is not the only permitted use of the evidence. Evidence of other acts or circumstances is admissible for non-character purposes such as motive, so the rule in D is not the sole basis for admission.

**Option A** is the best answer. Heroin and a needle in the defendant's possession one day after the crime suggest that he was a user with a continuing need for money to buy drugs. That gives him a reason to commit a crime for money, and motive is a proper non-character purpose under FRE 404(b).

**Option C** is the main alternative. The evidence is prejudicial, but its probative value on motive is not substantially outweighed by that prejudice. The FRE 403 standard favors admission unless the imbalance is substantial, so exclusion is not required.

Final Answer Option: A
```
