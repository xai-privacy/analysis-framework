# Question Evidence_166

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A passenger is suing a defendant for injuries suffered in the crash of a small airplane, alleging that the defendant had owned the plane and negligently failed to have it properly maintained. The defendant has asserted in defense that he never owned the plane or had any responsibility to maintain it. At trial, the passenger calls a witness to testify that the witness had sold to the defendant a liability insurance policy on the plane. The testimony of the witness is

Options:
A. inadmissible, because the policy itself is required under the original document rule.
B. inadmissible, because of the rule against proof of insurance where insurance is not itself at issue.
C. admissible to show that the defendant had little motivation to invest money in maintenance of the airplane.
D. admissible as some evidence of the defendant's ownership of or responsibility for the airplane.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a legal reasoning question from the Multistate Bar Examination. The question involves evidence rules, specifically about admissibility of testimony regarding a liability insurance policy. The passenger sues defendant for injuries from plane crash, alleging defendant owned plane and negligently failed to maintain it. Defendant denies ownership and responsibility. Passenger calls witness to testify that witness sold defendant a liability insurance policy on the plane. We need to determine admissibility.

Options:
A. Inadmissible because of original document rule (best evidence rule). The policy itself is required.
B. Inadmissible because of rule against proof of insurance where insurance is not itself at issue.
C. Admissible to show defendant had little motivation to invest money in maintenance.
D. Admissible as some evidence of defendant's ownership of or responsibility for the airplane.

We need to analyze under Federal Rules of Evidence (or common law, typical for MBE). The key issues: best evidence rule, relevance, and character evidence/insurance evidence.

First, the original document rule (best evidence rule) requires the original writing to prove its content if the content is at issue. Here, the witness is testifying that he sold a policy to defendant. The testimony is about the fact of sale, not about the specific terms of the policy. The best evidence rule applies when a party seeks to prove the content of a writing. Here, the witness is not reciting the content of the policy; he is testifying to the fact that he sold a policy. That is a fact that can be proved by testimony without the writing. The policy itself is not required to prove that a sale occurred. So A is likely incorrect.

Second, rule against proof of insurance: Generally, evidence that a person was insured against liability is not admissible to prove negligence or wrongful action. Federal Rule 411: "Evidence that a person was or was not insured against liability is not admissible to prove whether the person acted negligently or otherwise wrongfully." However, it may be admissible for other purposes, such as proof of agency, ownership, or control, or bias or prejudice of a witness. Here, the passenger is offering the insurance policy to show ownership or responsibility. That is a permissible purpose under Rule 411. So B says inadmissible because of rule against proof of insurance where insurance is not itself at issue. But here, insurance is being offered to prove ownership, which is a permissible purpose. So B is likely incorrect.

C: Admissible to show defendant had little motivation to invest money in maintenance. That seems like a character inference: because he had insurance, he might be less careful. That is exactly the kind of inference prohibited by Rule 411. Evidence of insurance cannot be used to show that a person acted negligently or had less motivation to be careful. So C is incorrect.

D: Admissible as some evidence of defendant's ownership of or responsibility for the airplane. This is a permissible purpose under Rule 411. The fact that defendant purchased liability insurance on the plane is circumstantial evidence that he owned or had responsibility for the plane. It is relevant to the issue of ownership. So D is correct.

Thus, the answer is D.

We need to provide explanation and final answer.</think>The testimony regarding the sale of a liability insurance policy is admissible to prove ownership or responsibility, which is a permissible purpose under evidence rules. The original document rule does not apply because the witness is testifying to the fact of the sale, not the policy's content. The rule against proof of insurance prohibits using insurance to show negligence, but here it is offered for a different, relevant purpose.

Final Answer Option: D
```
