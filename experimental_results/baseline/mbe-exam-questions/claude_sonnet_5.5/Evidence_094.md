# Question Evidence_094

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for copyright infringement for using in the defendant's book some slightly disguised house plans on which the plaintiff held the copyright. The plaintiff is prepared to testify that he heard the defendant's executive copyright assistant say that the defendant had obtained an advance copy of the plans from the plaintiff's office manager. The plaintiff's testimony is\n\nOptions:\nA. admissible as reporting a statement of an employee of a party opponent.\nB. admissible as a statement of a co-conspirator.\nC. inadmissible, because it is hearsay not within any exception.\nD. inadmissible, because there is no showing that the assistant was authorized to speak for the defendant.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic MBE question on the hearsay exclusion for statements by a party's agent or employee under FRE 801(d)(2)(D).

**Rule:** A statement is not hearsay if it is offered against an opposing party and was made by the party's agent or employee on a matter within the scope of that relationship, while the relationship existed. Authority to speak is not required, which is the key difference from the old "speaking authorization" test in 801(d)(2)(C).

**Application:** The plaintiff will testify that he heard the defendant's executive copyright assistant say the defendant obtained an advance copy of the plans from the plaintiff's office manager. The assistant is the defendant's employee. The statement concerns obtaining plans for use in the defendant's book, which is within the scope of a copyright assistant's duties. It is offered against the defendant. It is therefore admissible as a statement of an employee of a party opponent.

**Why the other options fail:**
- B: There is no showing of a conspiracy, and the statement would need to be made in furtherance of it.
- C: The statement falls within the 801(d)(2)(D) exclusion, so it is not inadmissible hearsay.
- D: Authority to speak is not required under 801(d)(2)(D); only that the statement concerned a matter within the scope of employment.

Possible concern: the statement relays what the office manager did, but the manager's act (giving the plans) is not offered for its truth as hearsay by a separate declarant. The assistant's statement is the only out-of-court assertion, and it is covered.

Final Answer Option: A
```
