# Question Evidence_219

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A cyclist sued a defendant corporation for injuries sustained when she was hit by a truck owned by the defendant and driven by its employee, who was making deliveries for the defendant. The day after the accident, the employee visited the cyclist in the hospital and said, "I'm sorry for what I did." At trial, the employee testified that he had exercised due care. Why is the cyclist's testimony relating what the defendant's employee said at the hospital admissible to prove negligence?

Options:
A. It is a prior inconsistent statement.
B. It is a statement against interest.
C. It is a statement by a party-opponent's agent.
D. It is a statement of then-existing state of mind.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are asked: "Why is the cyclist's testimony relating what the defendant's employee said at the hospital admissible to prove negligence?" The employee said "I'm sorry for what I did." At trial, the employee testified that he had exercised due care. So the statement "I'm sorry for what I did" implies an admission of fault or negligence. The question is about admissibility. The options are hearsay exceptions or non-hearsay categories. Let's analyze each.

A. Prior inconsistent statement: This is a statement that is inconsistent with the witness's trial testimony. Here, the employee testified that he exercised due care. His prior statement "I'm sorry for what I did" could be seen as inconsistent because it suggests he did something wrong. However, prior inconsistent statements are generally admissible to impeach, but not as substantive evidence unless they are under oath and subject to cross-examination (e.g., in a prior proceeding). Here, the statement was made at the hospital, not under oath. So it would be admissible only for impeachment, not to prove negligence. The question asks "admissible to prove negligence," meaning substantive evidence. So A is likely not correct because it would be hearsay if offered for the truth, and prior inconsistent statements are not automatically substantive evidence unless they meet certain conditions (like FRE 801(d)(1)(A) requires the declarant to testify and be subject to cross-examination, and the statement was given under oath at a prior proceeding). Here, it's just a casual statement. So A is not the best answer.

B. Statement against interest: This is a hearsay exception under FRE 804(b)(3) for statements that are against the declarant's pecuniary, proprietary, or penal interest when made. The employee's statement "I'm sorry for what I did" could be against his interest because it admits fault, potentially leading to liability. However, the statement against interest exception requires that the declarant be unavailable. Here, the employee is testifying at trial, so he is available. The exception for statements against interest applies only if the declarant is unavailable. Since the employee is available and testifying, this exception does not apply. Also, the statement might be considered an admission, but admissions by a party-opponent are not hearsay under FRE 801(d)(2). So B is not correct because the declarant is available and the exception requires unavailability.

C. Statement by a party-opponent's agent: Under FRE 801(d)(2)(D), a statement by an agent or employee of a party-opponent concerning a matter within the scope of that relationship and made during the existence of the relationship is not hearsay. Here, the employee was making deliveries for the defendant, so he was acting within the scope of employment. The statement "I'm sorry for what I did" relates to the accident that occurred during his employment. The statement was made the day after the accident, so the employment relationship still existed (he was still an employee). Therefore, this statement is an admission by a party-opponent through its agent, and it is admissible as non-hearsay. This seems correct.

D. Statement of then-existing state of mind: This is a hearsay exception under FRE 803(3) for statements of the declarant's then-existing state of mind, emotion, sensation, or physical condition. The statement "I'm sorry for what I did" expresses regret, which is a state of mind. However, to prove negligence, we need to prove that the employee was negligent. The statement "I'm sorry" might imply an admission of fault, but it is not directly a statement of then-existing state of mind that is relevant to prove the fact of negligence. The state of mind exception is typically used to prove intent, plan, motive, or emotional state, but not to prove the truth of the underlying facts. For example, "I am sorry" is an expression of regret, but it does not directly assert that he did something wrong; it implies it. However, the statement is being offered to prove that he did something wrong (negligence), which is a fact, not his state of mind. The state of mind exception does not allow the statement to prove the truth of the matter asserted (that he did something wrong) unless it is a statement of memory or belief to prove the fact remembered or believed, but that is specifically excluded under FRE 803(3) for statements of memory or belief to prove the fact remembered or believed, except in certain cases. So D is not appropriate.

Thus, the best answer is C: It is a statement by a party-opponent's agent. The employee is an agent of the defendant corporation, and his statement about the accident within the scope of employment is admissible as an admission.

Final Answer Option: C</think>The employee's statement "I'm sorry for what I did" is admissible as a non-hearsay admission under Federal Rule of Evidence 801(d)(2)(D), which covers statements by an agent or employee of a party-opponent concerning a matter within the scope of that relationship and made during the existence of the relationship. Here, the employee was acting within the scope of his employment when the accident occurred, and the statement was made the day after, while the employment relationship still existed. The statement directly relates to the accident and implies negligence, making it admissible to prove that element.

Option A is incorrect because a prior inconsistent statement is generally admissible only for impeachment, not as substantive evidence, unless it meets specific requirements (e.g., under oath in a prior proceeding), which are not satisfied here. Option B is incorrect because the statement-against-interest exception requires the declarant to be unavailable, but the employee testified at trial. Option D is incorrect because the then-existing state of mind exception does not allow a statement to prove the truth of the underlying facts (e.g., negligence) and excludes statements of memory or belief to prove the fact remembered or believed.

Final Answer Option: C
```
