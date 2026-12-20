# Question Evidence_015

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A defendant is tried for armed robbery of a bank. The defendant testified on direct examination that he had never been in the bank that had been robbed. His counsel asks, "What, if anything, did you tell the police when you were arrested?" If his answer would be, "I told them I had never been in the bank," this answer would be

Options:
A. admissible to prove that the defendant had never been in the bank.
B. admissible as a prior consistent statement.
C. inadmissible as hearsay not within any exception.
D. inadmissible, because it was a self-serving statement by a person with a substantial motive to fabricate.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given: "A defendant is tried for armed robbery of a bank. The defendant testified on direct examination that he had never been in the bank that had been robbed. His counsel asks, 'What, if anything, did you tell the police when you were arrested?' If his answer would be, 'I told them I had never been in the bank,' this answer would be"

Options:
A. admissible to prove that the defendant had never been in the bank.
B. admissible as a prior consistent statement.
C. inadmissible as hearsay not within any exception.
D. inadmissible, because it was a self-serving statement by a person with a substantial motive to fabricate.

We need to analyze under the Federal Rules of Evidence (or general evidence law for MBE). The defendant testifies on direct that he never was in the bank. Then his counsel asks what he told police when arrested. The answer would be that he told them he had never been in the bank. This is a prior out-of-court statement by the defendant, offered to prove the truth of the matter asserted (that he never was in the bank). That is hearsay. But there are exceptions. One is prior consistent statement? Under FRE 801(d)(1)(B), a prior consistent statement is not hearsay if it is offered to rebut an express or implied charge of recent fabrication or improper influence or motive, and the statement was made before the alleged fabrication or motive arose. Here, the defendant is testifying on direct, and his counsel is asking about his statement to police at arrest. There is no indication that there has been any impeachment or charge of fabrication yet. The statement is being introduced on direct examination. Typically, prior consistent statements are admissible only to rehabilitate after impeachment, not as substantive evidence unless they meet the conditions of 801(d)(1)(B). But here, the statement is being offered on direct, before any cross-examination. It might be considered self-serving and not admissible as substantive evidence. However, it could be admissible as a prior consistent statement if it is offered to rebut a charge of recent fabrication. But no such charge has been made yet. So it's likely not admissible under that exception. Also, it might be admissible as a statement of a party opponent? Under FRE 801(d)(2), a statement by a party opponent is not hearsay. The defendant is a party, and his own statement offered against him is admissible. But here, the statement is being offered by the defendant himself (his counsel) on direct. That is not "offered against" the party; it's offered by the party. The rule for party admissions is that they are admissible when offered by an opposing party. So a party cannot introduce his own prior statements as substantive evidence under the party admission exception because it's not against him. So that doesn't apply.

Thus, the statement is hearsay if offered for its truth. It is a prior out-of-court statement by the defendant. The defendant is now testifying, so the statement is consistent with his in-court testimony. But it's still hearsay. There is no exception that allows a party to introduce his own prior consistent statements simply to bolster his testimony. Under common law, prior consistent statements were generally inadmissible to corroborate unless they were used to rebut a charge of recent fabrication. Here, there is no such charge. So it's likely inadmissible hearsay. Option C says "inadmissible as hearsay not within any exception." Option D says "inadmissible, because it was a self-serving statement by a person with a substantial motive to fabricate." That is a common law objection, but under the Federal Rules, the reason is that it's hearsay. The "self-serving" label is not a separate ground; it's essentially that it's hearsay and not within an exception. So C is more precise. Also, note that the statement might be admissible as a prior consistent statement if it is offered to rebut an implied charge of fabrication. But on direct, there is no such charge yet. However, sometimes courts allow prior consistent statements on direct if the opposing party has indicated an intent to impeach, but generally not. The MBE likely expects that a prior consistent statement is not admissible on direct unless it meets the requirements of 801(d)(1)(B), which requires that it be offered to rebut a charge of recent fabrication. Since no such charge has been made, it's not admissible under that exception. Also, it's not admissible to prove the truth because it's hearsay. So answer is C.

But let's check option A: "admissible to prove that the defendant had never been in the bank." That would be substantive evidence, but it's hearsay. So no.

Option B: "admissible as a prior consistent statement." Under FRE 801(d)(1)(B), a prior consistent statement is not hearsay if it is offered to rebut an express or implied charge of recent fabrication or improper influence or motive, and the statement was made before the alleged fabrication or motive arose. Here, the statement was made at arrest, which is before any motive to fabricate? Actually, the defendant had a motive to fabricate from the beginning, but the rule requires that the statement be made before the motive to fabricate arose. If the motive arose at the time of arrest, then the statement is not prior to the motive. But typically, the motive to fabricate arises when the defendant is charged or when he has a reason to lie. At arrest, he might have a motive to lie. So it might not qualify. Moreover, there is no charge of recent fabrication yet. So B is incorrect.

Option D: "inadmissible, because it was a self-serving statement by a person with a substantial motive to fabricate." This is a common law objection, but under the Federal Rules, the statement is hearsay and not within an exception. The "self-serving" nature is not a separate ground; it's essentially the same as hearsay. However, some courts might exclude it as self-serving, but the better answer is that it's hearsay. Also, note that the statement is being offered by the defendant himself, so it's not being offered against him. So it's not a party admission. So it's hearsay. Thus, C is correct.

I recall that on direct examination, a party cannot introduce his own prior consistent statements to bolster his testimony because they are hearsay. So answer is C.

Thus, final answer: C.</think>The defendant's prior statement to the police is an out-of-court statement offered to prove the truth of the matter asserted—that he was never in the bank. This constitutes hearsay. No hearsay exception applies: it is not a party admission because it is offered by the defendant himself, not against him; it is not a prior consistent statement under Federal Rule of Evidence 801(d)(1)(B) because no charge of recent fabrication has been made, and the statement was made after any motive to fabricate arose. The "self-serving" nature is not a separate ground for exclusion under the Federal Rules; the proper basis is hearsay. Therefore, the statement is inadmissible as hearsay not within any exception.

Final Answer Option: C
```
