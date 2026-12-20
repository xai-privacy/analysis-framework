# Question Evidence_143

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
Plaza Hotel sued Plaza House Hotel for infringement of its trade name. To establish a likelihood of name confusion, plaintiff Plaza Hotel offers a series of memoranda which it had asked its employees to prepare at the end of each day listing instances during the day in which telephone callers, cab drivers, customers, and others had confused the two names. The memoranda should be

Options:
A. excluded, because they are more unfairly prejudicial and confusing than probative.
B. excluded, because they are hearsay not within any exception.
C. admitted, because they are records of regularly conducted business activity.
D. admitted, because they are past recollection recorded.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence admissibility in a trade name infringement case. The plaintiff offers memoranda prepared by employees at the end of each day listing instances of confusion. We need to determine whether these memoranda should be admitted or excluded, and under which rule.

Let's analyze each option:

A. Excluded because they are more unfairly prejudicial and confusing than probative. This is a Rule 403 balancing test. The memoranda are likely probative to show likelihood of confusion, but are they unfairly prejudicial? Possibly, but the main issue is likely hearsay. Rule 403 is a general exclusion, but we need to see if hearsay is the primary issue.

B. Excluded because they are hearsay not within any exception. The memoranda are out-of-court statements offered to prove the truth of the matter asserted (that confusion occurred). They are hearsay. Are there any exceptions? Option C suggests business records exception, Option D suggests past recollection recorded. We need to evaluate if either applies.

C. Admitted because they are records of regularly conducted business activity. This is the business records exception (FRE 803(6)). For this to apply, the records must be made at or near the time by a person with knowledge, kept in the course of regularly conducted business activity, and it must be the regular practice to make such records. Here, the memoranda are prepared at the end of each day listing instances of confusion. The employees are asked to prepare them. Is this a regularly conducted business activity? The hotel is in the business of operating a hotel, not necessarily recording instances of name confusion. However, if they are preparing these memoranda specifically for litigation, they might not be considered in the regular course of business. The business records exception requires that the record be made in the regular course of business, not for litigation. Here, the plaintiff "offers a series of memoranda which it had asked its employees to prepare" - it seems they were created specifically for the purpose of documenting confusion, likely in anticipation of litigation. That would not be in the regular course of business. So this exception likely does not apply.

D. Admitted because they are past recollection recorded. Past recollection recorded is a hearsay exception (FRE 803(5)) for a record that is a memorandum or record concerning a matter about which a witness once had knowledge but now has insufficient recollection to testify fully and accurately, shown to have been made or adopted by the witness when the matter was fresh in the witness's memory and to reflect that knowledge correctly. Here, the memoranda are prepared by employees at the end of each day. The employees could potentially testify about the instances. But the memoranda themselves are being offered. For past recollection recorded, the witness must be unable to testify from memory, and the record must be made when fresh. However, the question does not indicate that the employees are unavailable or have insufficient recollection. Moreover, the memoranda are being offered as evidence of the confusion, not as a record of a witness's past recollection. Typically, past recollection recorded is used when a witness testifies and adopts the record. Here, the plaintiff is offering the memoranda directly. Also, the memoranda are summaries of instances, not necessarily the original observations. The employees might have recorded each instance as it happened? But they prepared them at the end of each day, so they are based on memory. This could potentially qualify if the employees testify and say they don't remember the specific instances now. But the question doesn't provide that context. So likely not.

Given that the memoranda are prepared specifically for litigation, they are not business records. They are hearsay and likely not within an exception. So they should be excluded as hearsay. Option B seems correct.

But let's consider if there is any other nuance. The memoranda might be offered not for the truth but to show that the hotel received calls, etc., which could be relevant to show confusion? Actually, the fact that callers confused the names is itself the truth of the matter. The memoranda are being offered to prove that confusion occurred. So they are hearsay.

Also, Rule 403: Unfair prejudice? Possibly, but the main issue is hearsay. Usually, hearsay is the primary objection. So B is more specific.

Thus, answer is B.

Final Answer Option: B</think>The memoranda are out-of-court statements offered to prove the truth of the matter asserted—that instances of name confusion occurred—making them hearsay. They do not qualify as business records because they were prepared specifically for litigation, not in the regular course of business. The past recollection recorded exception is inapplicable without evidence that the employees lack present memory of the events. While Rule 403 could apply, the primary and more specific objection is hearsay, so exclusion under that rule is appropriate.

Final Answer Option: B
```
