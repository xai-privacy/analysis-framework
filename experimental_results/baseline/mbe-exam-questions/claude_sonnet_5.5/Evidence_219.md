# Question Evidence_219

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA cyclist sued a defendant corporation for injuries sustained when she was hit by a truck owned by the defendant and driven by its employee, who was making deliveries for the defendant. The day after the accident, the employee visited the cyclist in the hospital and said, \"I'm sorry for what I did.\" At trial, the employee testified that he had exercised due care. Why is the cyclist's testimony relating what the defendant's employee said at the hospital admissible to prove negligence?\n\nOptions:\nA. It is a prior inconsistent statement.\nB. It is a statement against interest.\nC. It is a statement by a party-opponent's agent.\nD. It is a statement of then-existing state of mind.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This question asks why the cyclist's testimony about the employee's hospital statement is admissible to prove negligence.

**Option A (prior inconsistent statement):** The employee testified at trial that he exercised due care, and "I'm sorry for what I did" is arguably inconsistent with that. But under FRE 801(d)(1)(A), a prior inconsistent statement is admissible substantively only if it was made under oath at a proceeding or deposition. This one was not. At most it would be admissible for impeachment, not to prove negligence. Option A is wrong.

**Option B (statement against interest):** This exception, FRE 804(b)(3), requires the declarant to be unavailable. The employee testified, so he is available. The exception does not apply, and Option B is wrong.

**Option C (statement by a party-opponent's agent):** Under FRE 801(d)(2)(D), a statement is not hearsay if it is offered against a party and was made by the party's agent or employee on a matter within the scope of that relationship, while the relationship existed. The employee was driving a delivery truck for the defendant. The accident arose from his work, and the statement concerns his driving. Many courts require that the statement relate to the scope of employment, and the statement about the driving accident satisfies that. The statement is admissible against the corporation as an admission by its agent. Option C is correct.

**Option D (then-existing state of mind):** This exception covers statements of present feelings or intent, not memory or belief about past events offered to prove the fact remembered. "I'm sorry for what I did" refers to past conduct, so it does not qualify. Option D is wrong.

Final Answer Option: C
```
