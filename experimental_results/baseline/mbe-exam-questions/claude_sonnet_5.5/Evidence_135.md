# Question Evidence_135

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant was charged with using a forged prescription from a doctor to obtain Percodan from a drugstore on May 1. At trial, the drugstore owner identified the defendant as the customer, but the defendant testified that he had not been in the store. In rebuttal, the prosecutor calls two additional drug store owners to testify that, on May 1, a man they identified as the defendant had presented prescriptions for Percodan from a doctor at their drug stores. The additional drug store owners' testimony is\n\nOptions:\nA. admissible, to prove a pertinent trait of the defendant's character and the defendant's action in conformity therewith.\nB. admissible, to identify the man who presented the prescription at the original drugstore.\nC. inadmissible, because it proves specific acts rather than reputation or opinion.\nD. inadmissible, because other crimes may not be used to show propensity.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic Rule 404(b) question. The prosecutor offers evidence of other crimes, namely the same defendant presenting Percodan prescriptions at other drugstores on the same day (May 1). The question is whether the evidence is offered for a permissible non-propensity purpose.

Permissible purposes under 404(b) include identity, common plan or scheme, modus operandi, knowledge, and absence of mistake. The defendant denies ever being in the store, so identity is the disputed issue. Three stores on the same day, each with a Percodan prescription from a doctor, suggest a common scheme. That makes the evidence relevant to identity apart from character.

Option A is wrong because it describes propensity reasoning, which is barred by Rule 404(a) and (b). Option C is wrong because it misstates the rule. Specific acts can be admitted under 404(b) for non-character purposes, and the reputation-or-opinion limit applies only when character is properly in issue. Option D is wrong because it overstates the rule. Other crimes are inadmissible only to show propensity, not for other purposes. Option B is correct because the evidence is admitted to identify the defendant as the person who presented the prescription at the original store.

One caution is that the same-day timing and the nearly identical method support the signature or common-scheme inference. Also, the forged prescription is not stated to be the same in the other stores, but the question treats the acts as similar enough. Still, B is clearly the best answer.

Final Answer Option: B
```
