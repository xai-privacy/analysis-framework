# Question Evidence_211

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant, alleging that she was seriously injured when the defendant ran a red light and struck her while she was walking in a crosswalk. During the defendant's case, a witness testified that the plaintiff had told him that she was \"barely touched\" by the defendant's car. On cross-examination, should the court allow the plaintiff to elicit from the witness the fact that he is an adjuster for the defendant's insurance company?\n\nOptions:\nA. No, because testimony about liability insurance is barred by the rules of evidence.\nB. No, because the reference to insurance raises a collateral issue.\nC. Yes, for both substantive and impeachment purposes.\nD. Yes, for impeachment purposes only.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This question turns on FRE 411 and on the rules for impeaching a witness for bias.

**Rule 411.** Evidence that a person was or was not insured against liability is not admissible to prove that the person acted negligently or otherwise wrongfully. The rule does not bar the evidence when it is offered for another purpose, and witness bias or prejudice is one of the purposes the rule names.

**Application.** The witness is an adjuster for the defendant's insurer. That fact shows he may be biased in favor of the defendant, because his employer would pay any judgment against the defendant. Bias is always relevant and is never a collateral matter. The plaintiff may therefore bring out the employment on cross-examination to impeach him.

**The options.**
- **A** is wrong because Rule 411 does not bar insurance evidence offered for a purpose other than showing negligence.
- **B** is wrong because bias is not a collateral issue.
- **C** is wrong because the evidence cannot be used substantively to show that the defendant was negligent or insured.
- **D** is correct. The evidence is admissible for impeachment only, to show bias.

Final Answer Option: D
```
