# Question Evidence_076

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
An issue in a plaintiff's action against a defendant for causing the plaintiff's back injury was whether the plaintiff's condition had resulted principally from a similar occurrence five years before, with which the defendant had no connection. The plaintiff called his treating physician, who offered to testify that when she saw the plaintiff after the latest occurrence, the plaintiff had told her that before the accident he had been working full time, without pain or limitation of motion, in a job that involved lifting heavy boxes. The physician's testimony should be

Options:
A. admitted, because it is a statement of the plaintiff's then existing physical condition.
B. admitted, because it is a statement made for purposes for medical diagnosis.
C. excluded, because it is hearsay, not within any exception.
D. excluded, because the plaintiff is available as a witness.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence: whether a physician's testimony about what the plaintiff told her regarding his condition before the accident is admissible. The plaintiff's statement to his treating physician: "before the accident he had been working full time, without pain or limitation of motion, in a job that involved lifting heavy boxes." This statement is about his past physical condition (before the accident). The issue is whether it is hearsay and if any exception applies.

Options:
A. admitted, because it is a statement of the plaintiff's then existing physical condition.
B. admitted, because it is a statement made for purposes for medical diagnosis.
C. excluded, because it is hearsay, not within any exception.
D. excluded, because the plaintiff is available as a witness.

We need to analyze under the Federal Rules of Evidence (or common law, typical for MBE). The statement is hearsay if offered to prove the truth of the matter asserted: that before the accident he was working without pain, etc. That is relevant to show his condition before the accident, which is at issue. So it is hearsay. But there are exceptions.

Option A: "then existing physical condition" - This refers to the hearsay exception for statements of then-existing state of mind, emotion, sensation, or physical condition (FRE 803(3)). However, that exception covers statements about the declarant's then-existing condition at the time of the statement. Here, the statement is about his condition before the accident, which is a past condition, not a then-existing condition. The statement was made after the latest occurrence (the current accident). So it is not a statement of his then-existing physical condition; it's a statement about his past condition. So A is incorrect.

Option B: "statement made for purposes of medical diagnosis" - This is FRE 803(4): statements made for purposes of medical diagnosis or treatment, describing medical history, past or present symptoms, pain, sensations, or the inception or general character of the cause or external source thereof. This exception covers statements about past medical history, including symptoms and causes. The plaintiff told his treating physician about his condition before the accident. That is a statement of medical history (his prior condition) and also possibly about the cause (the prior accident? Actually, he is describing his condition before the current accident). The statement is made to a physician for purposes of diagnosis or treatment. Typically, statements about past symptoms and history are admissible under this exception. The key is that the statement must be made for the purpose of medical diagnosis or treatment. Here, the physician is the treating physician, so likely the statement was made for that purpose. The statement describes his prior condition (no pain, full-time work) which is relevant to his medical history. So it seems to fall within the exception. However, note that the statement also includes that he was working a job lifting heavy boxes. That might be a description of his activities, which could be relevant to cause. Under FRE 803(4), statements about the cause or external source are admissible if reasonably pertinent to diagnosis or treatment. So this seems admissible. Therefore, B is likely correct.

Option C: excluded as hearsay not within any exception - but we have an exception, so C is wrong.

Option D: excluded because plaintiff is available as a witness - Availability of declarant is not a condition for hearsay exceptions under 803 (which are applicable regardless of availability). So D is wrong.

Thus, the best answer is B.

But let's double-check: Some might argue that the statement about working full time without pain is a statement of past condition, and the medical diagnosis exception specifically includes "medical history" and "past symptoms." So it's admissible. Also, note that the statement is being offered to prove the truth of the matter (that he was pain-free before). So it's hearsay but within exception.

Therefore, answer is B.</think>The physician's testimony recounts the plaintiff's statement about his physical condition before the accident, which is hearsay if offered to prove the truth of that condition. However, the statement was made to a treating physician for purposes of medical diagnosis or treatment, and it describes the plaintiff's medical history and past symptoms. Under Federal Rule of Evidence 803(4), such statements are admissible as an exception to the hearsay rule, regardless of the declarant's availability. The other options are incorrect: Option A misapplies the exception for then-existing physical condition, as the statement concerns past condition; Option C overlooks the applicable exception; and Option D incorrectly suggests that the declarant's availability bars admission.

Final Answer Option: B
```
