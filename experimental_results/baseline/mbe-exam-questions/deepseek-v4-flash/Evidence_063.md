# Question Evidence_063

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
In a plaintiff's negligence action against a defendant arising out of a multiple-car collision, a witness testified for the plaintiff that the defendant went through a red light. On cross-examination, the defendant seeks to question the witness about her statement that the light was yellow, made in a deposition that the witness gave in a separate action between a man and a woman. The transcript of the deposition is self-authenticating. On proper objection, the court should rule the inquiry

Options:
A. admissible for impeachment only.
B. admissible as substantive evidence only.
C. admissible for impeachment and as substantive evidence.
D. inadmissible, because it is hearsay, not within any exception.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given: "In a plaintiff's negligence action against a defendant arising out of a multiple-car collision, a witness testified for the plaintiff that the defendant went through a red light. On cross-examination, the defendant seeks to question the witness about her statement that the light was yellow, made in a deposition that the witness gave in a separate action between a man and a woman. The transcript of the deposition is self-authenticating. On proper objection, the court should rule the inquiry"

Options: A. admissible for impeachment only. B. admissible as substantive evidence only. C. admissible for impeachment and as substantive evidence. D. inadmissible, because it is hearsay, not within any exception.

We need to analyze under the Federal Rules of Evidence (since MBE uses FRE). The witness testified at trial that defendant went through a red light. In a prior deposition in a separate action, she said the light was yellow. That is a prior inconsistent statement. Under FRE 613, prior inconsistent statements can be used for impeachment. But also, under FRE 801(d)(1)(A), a prior inconsistent statement given under oath subject to penalty of perjury at a trial, hearing, or other proceeding, or in a deposition, is not hearsay and is admissible as substantive evidence. Here, the statement was made in a deposition in a separate action. A deposition is a proceeding where the witness is under oath and subject to penalty of perjury. So it qualifies as a prior inconsistent statement that is not hearsay under 801(d)(1)(A). However, note that the statement must be "inconsistent" with the witness's trial testimony. Here, at trial she said red, prior she said yellow. That is inconsistent. So it is admissible as substantive evidence and also for impeachment. But careful: The rule says: "A statement that meets the following conditions is not hearsay: (1) A Declarant-Witness’s Prior Statement. The declarant testifies and is subject to cross-examination about a prior statement, and the statement: (A) is inconsistent with the declarant’s testimony and was given under penalty of perjury at a trial, hearing, or other proceeding or in a deposition; ..." So yes, it is not hearsay, so it is admissible as substantive evidence. Also, it is admissible for impeachment. So the answer should be C: admissible for impeachment and as substantive evidence.

But check: The question says "on proper objection, the court should rule the inquiry". The defendant seeks to question the witness about her statement. That is cross-examination. The witness is present and can be cross-examined about the prior statement. So it's proper. The transcript is self-authenticating, so no authentication issue. So the inquiry is allowed. The only potential issue is whether the prior deposition in a separate action qualifies as "other proceeding" or "deposition". Yes, it is a deposition. So it's admissible as substantive evidence. So answer C.

Thus final answer: C.</think>The witness's prior statement in a deposition is inconsistent with her trial testimony. Under Federal Rule of Evidence 801(d)(1)(A), a prior inconsistent statement made under oath in a deposition is not hearsay and is admissible as substantive evidence, provided the witness is subject to cross-examination. Additionally, it is admissible for impeachment under Rule 613. Therefore, the inquiry is permissible for both purposes.

Final Answer Option: C
```
