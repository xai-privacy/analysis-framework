# Question Evidence_118

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nIn a federal court diversity action by a plaintiff against a defendant on an insurance claim, a question arose whether the court should apply a presumption that, where both husband and wife were killed in a common accident, the husband died last. Whether this presumption should be applied is to be determined according to\n\nOptions:\nA. traditional common law.\nB. federal statutory law.\nC. the law of the state whose substantive law is applied.\nD. the federal common law.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This question turns on Federal Rule of Evidence 302, which provides that in a civil case, state law governs the effect of a presumption regarding a claim or defense for which state law supplies the rule of decision.

The presumption that the husband died last is a presumption about a fact that bears on the substantive claim, here an insurance claim. Because the case is a diversity action, state substantive law supplies the rule of decision. Under Rule 302 and the Erie doctrine, the effect of the presumption is therefore determined by the law of the state whose substantive law applies.

The other options fail for these reasons:
- A: Traditional common law does not govern in federal court on this question.
- B: No federal statute controls the presumption, and Rule 302 itself points to state law.
- D: Federal common law does not apply to a state-law claim in diversity.

Final Answer Option: C
```
