# Question Evidence_106

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA man and his friend were charged with burglary of a warehouse. They were tried separately. At the man's trial, the friend testified that he saw the man commit the burglary. While the friend was still subject to recall as a witness, the man calls the friend's cellmate to testify that the friend said, \"I broke into the warehouse alone because [the man] was too drunk to help.\" The evidence of the friend's statement is\n\nOptions:\nA. admissible as a declaration against penal interest.\nB. admissible as a prior inconsistent statement.\nC. inadmissible, because it is hearsay not within any exception.\nD. inadmissible, because the statement is not clearly corroborated.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question. The friend testified at the man's trial that he saw the man commit the burglary. The man then calls the cellmate to testify that the friend said, "I broke into the warehouse alone because [the man] was too drunk to help."

**Prior inconsistent statement (B).** Under FRE 613(b), extrinsic evidence of a prior inconsistent statement is admissible to impeach if the witness is given an opportunity to explain or deny it. Because the friend is still subject to recall, that requirement is satisfied. The statement is inconsistent with the friend's testimony that the man committed the burglary. Offered for impeachment only, it is not hearsay. The option says only "admissible as a prior inconsistent statement," which is true for impeachment purposes, though it would not be admissible substantively under 801(d)(1)(A), because the statement was not made under oath at a proceeding.

**Declaration against penal interest (A).** Under FRE 804(b)(3), the declarant must be unavailable. The friend testified, so he is not unavailable, and this exception fails. Even if he were unavailable, the statement would be against his interest, but the exculpatory aspect for the man would require corroboration. Because unavailability is missing, A is wrong.

**C.** It is wrong because the statement is admissible for impeachment, which is a non-hearsay use.

**D.** The corroboration requirement applies only to the 804(b)(3) exception, which does not apply here.

The best answer is B.

Final Answer Option: B
```
