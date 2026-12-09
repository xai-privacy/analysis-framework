# Question Evidence_147

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for illegal discrimination, claiming that the defendant fired him because of his race. At trial, the plaintiff called a witness, expecting him to testify that the defendant had admitted the racial motivation. Instead, the witness testified that the defendant said that he had fired the plaintiff because of his frequent absenteeism. While the witness is still on the stand, the plaintiff offers a properly authenticated secret tape recording he had made at a meeting with the witness in which the witness related the defendant's admissions of racial motivation. The tape recording is\n\nOptions:\nA. admissible as evidence of the defendant's racial motivation and to impeach the witness's testimony.\nB. admissible only to impeach the witness's testimony.\nC. inadmissible, because it is hearsay not within any exception.\nD. inadmissible, because a secret recording is an invasion of the witness's right of privacy under the U.S. Constitution.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a prior inconsistent statement problem. The witness testified on the stand that the defendant said he fired the plaintiff for absenteeism. On the tape, the witness said the defendant admitted racial motivation. That makes the tape a prior inconsistent statement by the witness, and it can be used to impeach him under FRE 613 and 607.

Whether it can also be used substantively depends on FRE 801(d)(1)(A). That rule requires the prior inconsistent statement to have been given under penalty of perjury at a trial, hearing, other proceeding, or deposition. A secret tape recording made at an informal meeting does not meet that requirement, so it is not admissible as substantive evidence on that route.

Two other theories fail as well:
- The tape contains double hearsay. The witness's statement on the tape is hearsay. The defendant's underlying statement is a party-opponent admission, which is not hearsay. But the witness's own out-of-court statement still needs an exception, and none applies.
- The impeachment use does not need a hearsay exception, because the tape is offered only to show inconsistency and not for its truth.

Option A is wrong because the tape cannot come in as substantive evidence. Option C is wrong because the tape is admissible for the limited impeachment purpose. Option D is wrong because there is no constitutional privacy bar to a participant recording a conversation, and federal law permits one-party consent recording. Option B is correct.

Final Answer Option: B
```
