# Question Evidence_088

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
In a civil action for personal injury, the plaintiff alleges that he was beaten up by the defendant during an altercation in a crowded bar. The defendant's defense is that he was not the person who hit the plaintiff. To corroborate his testimony about the cause of his injuries, the plaintiff seeks to introduce, through the hospital records custodian, a notation in a regular medical record made by an emergency room doctor at the hospital where the plaintiff was treated for his injuries. The notation is: "Patient says he was attacked by [the defendant]." The notation is

Options:
A. inadmissible, unless the doctor who made the record is present at trial and available for cross-examination.
B. inadmissible as hearsay, not within any exception.
C. admissible as hearsay, within the exception for records of regularly conducted activity.
D. admissible as a statement made for the purpose of medical diagnosis or treatment.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence, specifically hearsay and exceptions. The plaintiff wants to introduce a notation in a medical record: "Patient says he was attacked by [the defendant]." The notation is made by an emergency room doctor in a regular medical record. The plaintiff seeks to introduce it through the hospital records custodian. The options are about admissibility.

We need to analyze hearsay issues. The statement is an out-of-court statement (the patient's statement to the doctor) recorded by the doctor. It is hearsay if offered to prove the truth of the matter asserted (that the defendant attacked him). The plaintiff wants to use it to corroborate his testimony, so it is for the truth. So it is hearsay. But there may be exceptions.

Option A: inadmissible unless doctor present for cross-examination. That sounds like the "present recollection refreshed" or something? Actually, it might refer to the business records exception requiring the maker to be available? But business records exception does not require the maker to be present; the custodian can lay foundation. So A is likely wrong.

Option B: inadmissible as hearsay, not within any exception. Is there an exception? Possibly medical diagnosis or treatment exception (FRE 803(4)) or business records (FRE 803(6)). The statement is "Patient says he was attacked by [the defendant]." That is a statement of the cause of injury. Under FRE 803(4), statements made for purposes of medical diagnosis or treatment and describing medical history, past or present symptoms, pain, or sensations, or the inception or general character of the cause or external source thereof insofar as reasonably pertinent to diagnosis or treatment. The patient's statement about who attacked him might be relevant to treatment? Usually, statements of identity of the assailant are not reasonably pertinent to diagnosis or treatment unless the identity is relevant to treatment (e.g., in child abuse cases, the identity of the abuser may be relevant for psychological treatment or to prevent further harm). But in a typical assault, the identity of the attacker is not medically relevant. The cause of injury (e.g., "attacked by someone") is relevant, but the specific name may not be. However, some courts have held that statements of identity are not within the exception unless they are pertinent to treatment. For example, in a case where a patient says "I was shot by John," the name is not needed for treatment. So likely, the statement "attacked by [the defendant]" is not within the medical diagnosis exception because the identity is not pertinent to treatment. But we need to consider the business records exception. The notation is in a regular medical record made by a doctor. Under FRE 803(6), records of regularly conducted activity are admissible if made at or near the time, by a person with knowledge, etc. However, the business records exception does not allow hearsay within hearsay unless each part falls within an exception. The doctor's notation is a record of the patient's statement. The patient's statement is hearsay, and it is not within a business records exception because the patient is not acting in the regular course of business. So the notation is double hearsay: the patient's statement to the doctor, and the doctor's recording of it. For the business records exception to apply, both levels must be within exceptions. The doctor's recording is a business record, but the patient's statement is not a business record. So the notation might be admissible if the patient's statement itself falls within an exception, such as the medical diagnosis exception. So we need to see if the patient's statement qualifies under 803(4). If it does, then the business record can incorporate it. Alternatively, the statement could be admissible as a present sense impression or excited utterance? But the facts don't indicate that. The patient told the doctor later, not at the time of the event. So likely not.

Option C: admissible as hearsay, within the exception for records of regularly conducted activity. That is the business records exception. But as noted, the patient's statement is not a business record, so the notation is double hearsay. However, under FRE 803(6), if the business record contains hearsay, it may still be admissible if the hearsay is within an exception. So the business records exception alone does not cover the patient's statement. So C is not correct unless the patient's statement is also within an exception. But the option says "within the exception for records of regularly conducted activity" meaning the entire notation is admissible under that exception. That is not correct because the patient's statement is not a record of regularly conducted activity. So C is likely wrong.

Option D: admissible as a statement made for the purpose of medical diagnosis or treatment. That is the exception under FRE 803(4). But as discussed, the identity of the attacker is usually not pertinent to diagnosis or treatment. However, there are nuances. In some jurisdictions, statements of causation are admissible, but the specific identity may be excluded. The question says "Patient says he was attacked by [the defendant]." The cause is "attacked" which is relevant, but the name is not. The exception covers "the inception or general character of the cause or external source thereof" but not necessarily the specific identity. For example, "I was hit by a car" is admissible, but "I was hit by John's car" might be if the identity is relevant to treatment (e.g., if John's car had some chemical). Generally, the identity of the assailant is not medically relevant. So many courts would exclude the name. However, there is a split. The Federal Rules Advisory Committee Notes indicate that statements of fault are not ordinarily admissible under this exception. So D is likely not correct.

But wait: The question is from the Multistate Bar Examination, which tests general common law principles? Actually, the MBE uses the Federal Rules of Evidence as a guide, but it's not strictly federal. Typically, the MBE follows the majority view. Under the common law, the medical treatment exception often includes statements of causation but not fault. The identity of the assailant is usually considered a statement of fault. So D is probably not the best answer.

Let's reconsider option A: "inadmissible, unless the doctor who made the record is present at trial and available for cross-examination." That sounds like the "past recollection recorded" or something? Actually, for business records, the custodian can lay foundation; the maker need not be present. So A is not correct.

Option B: "inadmissible as hearsay, not within any exception." That might be correct if no exception applies. But is there any other exception? Possibly the statement could be an excited utterance? The patient told the doctor later, not necessarily excited. The facts don't say it was made under stress. So likely not. Also, it could be a statement of then-existing physical condition? But it's about past event. So not.

Thus, the notation is hearsay and likely not within any exception. However, we must consider that the plaintiff is seeking to introduce it through the hospital records custodian. The medical record itself is a business record, but the patient's statement within it is hearsay. Under FRE 803(6), if the business record contains hearsay, it is admissible only if the hearsay is within an exception. So the notation is double hearsay. The patient's statement might be admissible under the medical diagnosis exception if it is pertinent. But as argued, identity is not pertinent. So the notation is inadmissible hearsay. Therefore, B seems correct.

But let's double-check: Some courts have held that statements of identity are admissible under the medical treatment exception if the identity is relevant to treatment, e.g., in cases of domestic violence or child abuse where the identity of the abuser may affect psychological treatment or the need to report. However, the general rule is that statements of fault are not admissible. The MBE likely follows the traditional view. Also, the question says "to corroborate his testimony about the cause of his injuries" - the plaintiff wants to use it to prove that the defendant attacked him. So it's for the truth. The notation is a record of the patient's statement. The patient is the plaintiff, who will testify. So the plaintiff could testify himself. But the plaintiff wants to introduce the medical record to corroborate. That is hearsay. The best answer is likely B.

However, there is also the possibility that the statement is not hearsay because it is a prior consistent statement? But it's not being used to rehabilitate, and it's not under oath. So no.

Thus, I think B is correct.

But let's see option D: Some might argue that the statement "attacked by [the defendant]" is a statement of the cause of injury, which is within the exception. The exception covers "the inception or general character of the cause or external source thereof." The "external source" is the attack, but the specific identity is not the "general character." The phrase "attacked by [the defendant]" includes the identity. Many courts exclude the identity. For example, in a famous case, a patient says "I was shot by John" - the name is not admissible under the medical treatment exception. So D is likely incorrect.

Therefore, the answer is B.

But wait: There is also the possibility that the notation is admissible as a business record if the doctor's notation is a record of the patient's statement, and the patient's statement is not hearsay because it is an admission by a party-opponent? The plaintiff is the one offering it, and the defendant is the opponent. The statement is made by the plaintiff, not the defendant. So it's not an admission by the defendant. It's the plaintiff's own statement, which is hearsay if offered by the plaintiff. So no.

Thus, B is correct.

Final Answer Option: B</think>The notation in the medical record is an out-of-court statement offered to prove the truth of the matter asserted—that the defendant attacked the plaintiff. This constitutes hearsay. The statement does not fall within the hearsay exception for records of regularly conducted activity (business records) because it contains double hearsay: the patient’s statement to the doctor is not itself a business record, and no exception applies to that underlying statement. The medical diagnosis or treatment exception typically excludes statements of fault or identity, as the specific name of the assailant is not reasonably pertinent to diagnosis or treatment. Thus, the notation is inadmissible hearsay without a valid exception.

Final Answer Option: B
```
