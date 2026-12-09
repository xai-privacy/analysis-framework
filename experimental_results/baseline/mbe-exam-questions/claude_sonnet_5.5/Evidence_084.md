# Question Evidence_084

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for damages arising out of an automobile collision. At trial, the plaintiff called an eyewitness to the collision. The plaintiff expected the eyewitness to testify that she had observed the defendant's automobile for five seconds prior to the collision and estimated the defendant's speed at the time of the collision to have been 50 miles per hour. Instead, the eyewitness testified that she estimated the defendant's speed to have been 25 miles per hour. Without finally excusing the eyewitness as a witness, the plaintiff then called a police officer to testify that the eyewitness had told him during his investigation at the accident scene that the defendant \"was doing at least 50.\" The police officer's testimony is\n\nOptions:\nA. admissible as a present sense impression.\nB. admissible to impeach the eye witness.\nC. inadmissible, because the plaintiff may not impeach his own witness.\nD. inadmissible, because it is hearsay, not within any exception.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic MBE question about prior inconsistent statements used to impeach a party's own witness.

**Rule 607:** Any party, including the party that called the witness, may attack the witness's credibility. The old common-law rule against impeaching one's own witness (option C) no longer applies.

**Prior inconsistent statement:** The eyewitness testified at trial to 25 mph. Earlier, at the scene, she told the officer the defendant was "doing at least 50." That is inconsistent. Under Rule 613(b), extrinsic evidence of the statement is admissible if the witness has a chance to explain or deny it. The plaintiff did not finally excuse the witness, so she can still be recalled to explain or deny, and the foundation requirement is satisfied.

**Hearsay:** Offered to impeach, the statement is not offered for its truth, so it is not hearsay. Under Rule 801(d)(1)(A), it would be non-hearsay substantive evidence only if it had been made under oath at a proceeding. A statement to a police officer at the scene was not under oath, so it cannot come in substantively. It is still admissible for impeachment, so option D is wrong because it overlooks the non-hearsay impeachment use.

**Present sense impression (A):** The statement described the speed as the witness observed it, but it was made after the collision, at the scene during the investigation. It was not made while or immediately after perceiving the event. This is a weak fit, and B is the better answer.

The testimony is admissible to impeach the eyewitness.

Final Answer Option: B
```
