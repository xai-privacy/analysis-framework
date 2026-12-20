# Question Evidence_213

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A plaintiff sued his insurance company for the proceeds of a casualty insurance policy covering his 60-foot yacht, claiming that the yacht was destroyed by an accidental fire. The company denied liability, claiming that the plaintiff hired his friend to set the fire. In the hospital the day after the fire, the friend, who had been badly burned in the fire, said to his wife, in the presence of an attending nurse, "I was paid to set the fire." Two weeks later, the friend died of an infection resulting from the burns. At trial, the insurance company called the wife to testify to the friend's statement. Is the wife's testimony admissible over the plaintiff's objection?

Options:
A. No, because the marital privilege survives the communicating spouse's death.
B. No, because the statement was made after the conspiracy ended.
C. Yes, because it is a statement against interest.
D. Yes, because it is a statement by a co-conspirator.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence admissibility. The scenario: plaintiff sues insurance company for proceeds of a policy on yacht destroyed by fire. Insurance company claims plaintiff hired friend to set fire. Friend, badly burned, said to his wife in presence of nurse: "I was paid to set the fire." Friend died two weeks later from infection. At trial, insurance company calls wife to testify to friend's statement. Plaintiff objects. Question: Is wife's testimony admissible? Options: A. No, because marital privilege survives communicating spouse's death. B. No, because statement was made after conspiracy ended. C. Yes, because it is a statement against interest. D. Yes, because it is a statement by a co-conspirator.

We need to analyze under evidence law, likely Federal Rules of Evidence or common law. The question is from MBE, so we consider general principles.

First, the statement: "I was paid to set the fire." This is an admission by the friend that he committed arson. The friend is deceased. The wife is being called to testify about the statement. The plaintiff objects. The insurance company wants to introduce the statement as evidence that the friend set the fire, presumably to show that the plaintiff hired him (conspiracy or agency). The statement is hearsay if offered to prove the truth of the matter asserted (that he was paid to set the fire). So we need a hearsay exception or exclusion.

Option C: statement against interest. Under FRE 804(b)(3), a statement against interest is admissible if the declarant is unavailable. Here, the friend is dead, so unavailable. The statement is against his penal interest because it admits to arson (a crime). Also, it is against his pecuniary interest? Possibly. But note: statement against interest requires that the declarant knew it was against his interest when made. Here, he said "I was paid to set the fire." That is clearly against his interest because it implicates him in a crime. So it qualifies as a statement against interest. However, there is a requirement that the statement is supported by corroborating circumstances if it is a statement against penal interest offered to exculpate the accused? Actually, FRE 804(b)(3) says: "A statement that: (A) a reasonable person in the declarant's position would have made only if the person believed it to be true because, when made, it was so contrary to the declarant's proprietary or pecuniary interest or had so great a tendency to invalidate the declarant's claim against someone else or to expose the declarant to civil or criminal liability; and (B) is supported by corroborating circumstances that clearly indicate its trustworthiness, if it is offered in a criminal case as one that tends to expose the declarant to criminal liability." This is a civil case, so the corroboration requirement does not apply. So statement against interest is admissible in civil cases without corroboration. So option C seems correct.

Option D: statement by a co-conspirator. Under FRE 801(d)(2)(E), statements by a co-conspirator made during and in furtherance of the conspiracy are not hearsay. But here, the statement was made after the fire, after the conspiracy ended? The conspiracy was to set the fire. The fire occurred, so the conspiracy likely ended. The statement was made the day after the fire. It is not in furtherance of the conspiracy; it is a confession. So it likely does not qualify as a co-conspirator statement. Also, the friend is dead, but that doesn't matter for co-conspirator exception; it's a non-hearsay rule. But the statement must be made during the conspiracy and in furtherance. Here, it was after the conspiracy ended, so not admissible under that rule. Option B says "No, because the statement was made after the conspiracy ended." That is a reason to exclude under co-conspirator rule, but the question is whether the testimony is admissible. Option D says it is admissible as a co-conspirator statement, which is likely incorrect. So D is wrong.

Option A: marital privilege. The wife is being called to testify about a statement made by her husband. There is a marital privilege that protects confidential communications between spouses. However, the statement was made in the presence of an attending nurse. That means it was not confidential because a third party was present. So the marital privilege does not apply because the communication was not confidential. Also, the privilege is held by the spouse, and it may survive death? Actually, the marital communications privilege survives the death of the spouse, but only for confidential communications. Here, it was not confidential. So A is incorrect because the statement was not confidential. Also, the privilege is for the spouse to refuse to testify, but here the wife is being called to testify; she might assert the privilege, but the question is about admissibility over plaintiff's objection. The plaintiff is not the spouse; the plaintiff objects. The privilege belongs to the spouse, not to the plaintiff. So the plaintiff cannot assert the marital privilege. So A is wrong on multiple grounds.

Option B: "No, because the statement was made after the conspiracy ended." This is a reason to exclude if offered as a co-conspirator statement, but the insurance company might be offering it under another theory. The question asks if the testimony is admissible. Option B says it is not admissible because of that reason. But we have a valid hearsay exception (statement against interest) that might make it admissible regardless. So B is not a correct reason to exclude if there is another basis for admissibility. So B is incorrect.

Thus, the best answer is C: Yes, because it is a statement against interest.

But we need to consider if there are any other issues. The statement was made to the wife, but in presence of nurse. That doesn't affect statement against interest. The declarant is unavailable (dead). The statement is against his penal interest. So it is admissible under FRE 804(b)(3). In a civil case, no corroboration needed. So C is correct.

Thus, final answer: C.</think>The wife's testimony about the friend's statement is admissible as a statement against interest. The friend is unavailable due to death, and his statement admitting to being paid to set the fire exposes him to criminal liability, making it against his penal interest. In a civil case, no corroboration is required for such statements. The marital privilege does not apply because the statement was made in the presence of a nurse, destroying confidentiality, and the plaintiff cannot assert the privilege. The co-conspirator exception fails because the statement was made after the conspiracy ended and not in furtherance of it.

Final Answer Option: C
```
