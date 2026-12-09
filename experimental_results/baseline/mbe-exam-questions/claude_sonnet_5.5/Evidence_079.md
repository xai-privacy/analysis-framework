# Question Evidence_079

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nParmott sued Dexter in an automobile collision case. At trial, Parmott wishes to show by extrinsic evidence that Wade, Dexter's primary witness, is Dexter's partner in a gambling operation. This evidence is\n\nOptions:\nA. admissible as evidence of Wade's character.\nB. admissible as evidence of Wade's possible bias in favor of Dexter.\nC. inadmissible, because criminal conduct can be shown only by admission or record of conviction.\nD. inadmissible, because bias must be shown on cross-examination and not by extrinsic evidence.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
Extrinsic evidence that a witness has a relationship with a party, such as a business or criminal partnership, is admissible to show bias or interest. Bias is never a collateral matter. Under United States v. Abel, bias may be shown by extrinsic evidence, although a foundation is usually laid first by giving the witness a chance to explain or deny.

- **Option A** is wrong. The evidence is not offered to show Wade's character, and extrinsic evidence of bad acts for character or truthfulness is generally not allowed under Rule 608(b).
- **Option B** is correct. The partnership shows a motive to favor Dexter, which goes to bias.
- **Option C** is wrong. The evidence is not offered to prove criminal conduct as impeachment of character. It is offered to show the relationship, and the rule limiting proof of crimes to convictions applies to Rule 609 character impeachment, not to bias.
- **Option D** is wrong. Bias may be shown by extrinsic evidence, not only on cross-examination.

Final Answer Option: B
```
