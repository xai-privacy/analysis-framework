# Question Evidence_204

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant was on trial for perjury for having falsely testified in an earlier civil case that he knew nothing about a business fraud. In the perjury trial, the defendant again testified that he knew nothing about the business fraud. In rebuttal, the prosecutor called a witness to testify that after the civil trial was over, the defendant admitted to the witness privately that he had known about the fraud. Is the witness's testimony in the perjury trial admissible?\n\nOptions:\nA. Yes, but only to impeach the defendant's testimony.\nB. Yes, both to impeach the defendant's testimony and as substantive evidence of the perjury.\nC. No, because it is hearsay not within any exception.\nD. No, because it relates to the business fraud and not to the commission of perjury.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The witness would testify that the defendant admitted, after the civil trial, that he had known about the fraud. That is a statement by a party-opponent offered against him, so under FRE 801(d)(2) it is not hearsay. Hearsay exceptions do not matter here, which rules out C.

The statement is relevant to the perjury charge. It tends to show that the defendant's civil-trial testimony, that he knew nothing, was false. That falsity is an element of perjury. This rules out D.

Because an opposing party's statement is non-hearsay, it comes in as substantive evidence. It is not limited to impeachment. The defendant also testified at the perjury trial that he knew nothing, so the admission contradicts that testimony as well. It serves both purposes, and limiting it to impeachment would be wrong. This rules out A.

Under federal practice, a prior inconsistent statement is substantive only if made under oath. The admission here is not offered as a prior inconsistent statement of a testifying witness. It is offered as a party admission, and that doctrine has no oath requirement.

**Final Answer Option: B**

Final Answer Option: B
```
