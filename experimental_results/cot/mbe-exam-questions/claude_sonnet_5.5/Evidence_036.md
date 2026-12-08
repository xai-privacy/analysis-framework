# Question Evidence_036

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant for injuries the plaintiff received in an automobile accident. The plaintiff claims the defendant was negligent in (a) exceeding the posted speed limit of 35 m.p.h., (b) failing to keep a lookout, and (c) crossing the center line. The defendant testified on his own behalf that he was going 30 m.p.h. On cross-examination, the plaintiff's counsel did not question the defendant with regard to his speed. Subsequently, the plaintiff's counsel calls a police officer to testify that, in his investigation following the accident, the defendant told him he was driving 40 m.p.h. The police officer's testimony is\n\nOptions:\nA. admissible as a prior inconsistent statement.\nB. admissible as an admission.\nC. inadmissible, because it lacks a foundation.\nD. inadmissible, because it is hearsay not within any exception.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**

The question is whether a police officer may testify that the defendant told him, after the accident, that he was driving 40 m.p.h. The defendant had testified at trial to 30 m.p.h. and was never cross-examined about the earlier statement. The area of law is evidence: hearsay, party admissions, and prior inconsistent statements.

**Step 2 – Rule**

- Hearsay is an out-of-court statement offered for the truth of the matter asserted. It is inadmissible unless it is excluded from the definition or falls within an exception.
- Under FRE 801(d)(2), a statement is not hearsay if it is offered against a party and was made by that party in an individual or representative capacity. This is an admission by a party-opponent.
  - No firsthand knowledge is required.
  - The statement need not have been against interest when made.
  - It is substantive evidence of the facts asserted.
  - No special foundation is required, and the party need not first be confronted with it.
- A prior inconsistent statement of a witness is hearsay when offered for its truth, unless it was made under oath at a proceeding (FRE 801(d)(1)(A)). Otherwise it is usable only to impeach. Extrinsic evidence of it ordinarily requires that the witness have an opportunity to explain or deny it (FRE 613(b)). That requirement does not apply to statements of a party-opponent.

**Step 3 – Application**

- The statement was made by the defendant, who is the opposing party, and the plaintiff offers it against him. It is a party admission and therefore not hearsay.
- The statement concerns speed, which is directly relevant to negligence, because the posted limit was 35 m.p.h.
- It was made to a police officer, not under oath at a formal proceeding. It therefore does not qualify under 801(d)(1)(A) as substantive evidence of a prior inconsistent statement. It would be usable only for impeachment, which makes Option A the weaker characterization.
- The plaintiff's failure to ask the defendant about the statement on cross-examination does not matter, because admissions need no foundation.
- The officer heard the statement directly, so there is no second layer of hearsay.

**Step 4 – Conclusion**

- **A** is wrong as the best answer. The statement was not made under oath, so it could come in only for impeachment under that theory. It is also unnecessary to treat it that way, because it is admissible substantively as an admission.
- **B** is correct. The statement is a party-opponent admission, which is non-hearsay and admissible for its truth.
- **C** is wrong. No foundation is needed for a party's own admission, so the failure to confront the defendant is irrelevant.
- **D** is wrong. The statement is not hearsay at all, because it is excluded from the definition under 801(d)(2).

Final Answer Option: B
```
