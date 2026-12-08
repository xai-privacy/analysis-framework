# Question Evidence_156

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA construction company sued a development company for money owed on a cost-plus contract that required notice of proposed expenditures beyond original estimates. The defendant asserted that it never received the required notice. At trial the plaintiff calls a witness, its general manager, to testify that it is the plaintiff's routine practice to send cost overrun notices as required by the contract. The witness also offers a photocopy of the cost overrun notice letter to the defendant on which the plaintiff is relying, and which he has taken from the plaintiff's regular business files. On the issue of giving notice, the letter copy is\n\nOptions:\nA. admissible, though hearsay, under the business record exception.\nB. admissible, because of the routine practices of the company.\nC. inadmissible, because it is hearsay not within any exception.\nD. inadmissible, because it is not the best evidence of the notice.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
Is a photocopy of a cost-overrun notice letter, taken from the plaintiff's files and supported by testimony about the company's routine practice of sending such notices, admissible to prove that notice was given? The governing area is Evidence: hearsay, habit and routine practice, and the best evidence rule.

**Step 2 — Rule**
- **Hearsay** is an out-of-court statement offered for its truth. A statement that is itself a legally operative act, such as a notice required by a contract, is a verbal act. It is not offered for its truth, so it is not hearsay.
- **Routine practice (FRE 406)** makes evidence of an organization's routine practice admissible to prove that on a particular occasion it acted in accordance with that practice. No corroboration or eyewitness is required.
- **Business records (FRE 803(6))** cover records of regularly conducted activity, made at or near the time by someone with knowledge, and kept in the ordinary course of business. They are relevant when the document's contents are offered for their truth.
- **Best evidence rule (FRE 1002, 1003)** requires the original to prove a writing's contents, but a duplicate (such as a photocopy) is admissible unless there is a genuine question about authenticity or unfairness.

**Step 3 — Application**
- The plaintiff offers the letter to show that notice was sent, which the contract required. The letter's content is not offered to prove that the overrun facts are true. It is offered because sending it was the operative act. The letter is therefore not hearsay, and no exception is needed.
- The general manager's testimony that the company routinely sends such notices is admissible routine-practice evidence. It supports the inference that this notice was sent, and the letter copy is the notice that was sent.
- The business records exception does not fit well. The letter is outgoing correspondence, not a record of an event made by someone with knowledge, and the exception is unnecessary anyway.
- The best evidence rule is satisfied because a photocopy is a duplicate. The original would have been sent to the defendant, so the plaintiff's copy is an acceptable substitute.

**Step 4 — Conclusion**
Option B is the best answer. The letter is admissible on the issue of notice, and the company's routine practice supports the inference that it was sent.
- **A** is wrong because the letter is not hearsay in this use, and the business records exception is not the proper basis.
- **C** is wrong because the letter is a verbal act offered to show notice, not an out-of-court assertion offered for its truth.
- **D** is wrong because a photocopy duplicate is admissible under FRE 1003.

Final Answer Option: B
```
