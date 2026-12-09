# Question Evidence_096

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA corporation sued a defendant for ten fuel oil deliveries not paid for. The defendant denied that the deliveries were made. At trial, the corporation calls its office manager to testify that the corporation's employees always record each delivery in duplicate, give one copy to the customer, and place the other copy in the corporation's files; that he (the office manager) is the custodian of those files; and that his examination of the files before coming to court revealed that the ten deliveries were made. The office manager's testimony that the invoices show ten deliveries is\n\nOptions:\nA. admissible, because it is based on regularly kept business records.\nB. admissible, because the office manager has first-hand knowledge of the contents of the records.\nC. inadmissible, because the records must be produced in order to prove their contents.\nD. inadmissible, because the records are self-serving.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic MBE question on the best evidence rule (original document rule). The office manager is testifying to the contents of the invoices, which is the very thing the rule covers. Under FRE 1002, proving the content of a writing requires the original, or a duplicate under 1003, unless an exception applies. The testimony is offered to prove what the records say, and the corporation has not shown that the originals are unavailable, so no exception applies. The records must be produced.

Option A is wrong because the business records exception answers the hearsay problem, not the best evidence problem. The office manager's testimony about what the records show still has to satisfy the original document rule.

Option B is wrong because reading the records gives him knowledge of their contents, but that does not excuse the need to produce them. Under the best evidence rule, personal knowledge of a document's contents gained by reading it does not substitute for the document.

Option D is wrong because business records are not excluded as self-serving. That is not a valid ground of exclusion.

Rule 1006 (summaries) might be raised, but it requires that the underlying records be made available to the other party, and the question does not suggest this was done. Option C is the best answer.

Final Answer Option: C
```
