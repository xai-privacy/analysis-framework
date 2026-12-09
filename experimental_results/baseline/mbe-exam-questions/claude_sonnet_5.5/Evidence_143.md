# Question Evidence_143

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nPlaza Hotel sued Plaza House Hotel for infringement of its trade name. To establish a likelihood of name confusion, plaintiff Plaza Hotel offers a series of memoranda which it had asked its employees to prepare at the end of each day listing instances during the day in which telephone callers, cab drivers, customers, and others had confused the two names. The memoranda should be\n\nOptions:\nA. excluded, because they are more unfairly prejudicial and confusing than probative.\nB. excluded, because they are hearsay not within any exception.\nC. admitted, because they are records of regularly conducted business activity.\nD. admitted, because they are past recollection recorded.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question. The memoranda were prepared at the plaintiff's request, specifically for litigation, and they record statements by outsiders (callers, cab drivers, customers) who have no business duty to report accurately.

**Option C (business records):** The memoranda were not made in the regular course of business. They were prepared at the employer's request for the lawsuit. More importantly, the outsiders who confused the names had no business duty to report accurately, so there is a multiple hearsay problem. The business records exception covers the employee's record, but not the outsiders' statements unless another exception applies. Option C fails.

**Option D (past recollection recorded):** This exception applies only when a witness testifies that they once knew a matter but now cannot recall it well enough to testify fully. It also requires that the witness made or adopted the record when the matter was fresh and that the record was accurate. No such foundation is laid here. The memoranda are also offered as exhibits, not read in as a recorded recollection after a failure of memory. Option D fails.

**Option A (Rule 403):** The memoranda are probative of confusion, and nothing suggests unfair prejudice. Option A fails.

**Option B (hearsay):** The question is whether the statements are hearsay. The outsiders' statements (for example, a caller asking for "Plaza House" when they meant "Plaza") might be offered not for their truth but as circumstantial evidence of confusion, which is a non-hearsay use or a state-of-mind use. The employees' memoranda, however, are out-of-court written statements offered to prove that the confusion occurred. That is hearsay, and no exception fits, since the business records exception fails and the memoranda were made for litigation.

The answer is B.

Final Answer Option: B
```
