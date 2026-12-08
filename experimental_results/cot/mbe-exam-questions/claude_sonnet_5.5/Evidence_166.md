# Question Evidence_166

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA passenger is suing a defendant for injuries suffered in the crash of a small airplane, alleging that the defendant had owned the plane and negligently failed to have it properly maintained. The defendant has asserted in defense that he never owned the plane or had any responsibility to maintain it. At trial, the passenger calls a witness to testify that the witness had sold to the defendant a liability insurance policy on the plane. The testimony of the witness is\n\nOptions:\nA. inadmissible, because the policy itself is required under the original document rule.\nB. inadmissible, because of the rule against proof of insurance where insurance is not itself at issue.\nC. admissible to show that the defendant had little motivation to invest money in maintenance of the airplane.\nD. admissible as some evidence of the defendant's ownership of or responsibility for the airplane.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether a witness may testify that he sold the defendant a liability insurance policy on the plane, when the passenger offers that testimony to prove the defendant owned the plane or was responsible for maintaining it. The governing area is evidence: FRE 411 (liability insurance), FRE 1002 (best evidence), and FRE 401–403 (relevance).

**Step 2 — Rule**
- FRE 411: Evidence that a person was or was not insured against liability is not admissible to prove that the person acted negligently or otherwise wrongfully. The court may admit it for another purpose, such as proving ownership or control, or bias or prejudice of a witness.
- FRE 1002 (original document rule): The original is required to prove the content of a writing. It does not apply when a witness testifies from personal knowledge about a fact, such as a transaction, even though a document also records that fact.
- FRE 401/403: Evidence is relevant if it has any tendency to make a fact of consequence more or less probable. It may be excluded if unfair prejudice substantially outweighs its probative value.

**Step 3 — Application**
- Best evidence: The witness is testifying that he sold the policy to the defendant. That is a fact within his personal knowledge, and he is not describing the policy's terms. Rule 1002 is not triggered.
- Rule 411: The passenger is not offering the insurance to show negligence. The defendant denies ownership and responsibility, so ownership and control are disputed. Rule 411 expressly permits proof of insurance for those purposes, so the exclusion does not apply.
- Relevance: A person who buys liability insurance on a plane is more likely to own it or be responsible for it. The evidence is not conclusive, but it is "some evidence," and that is enough for relevance.
- Option C: Arguing that insurance gives the defendant little motivation to maintain the plane is exactly the propensity-to-be-careless inference that Rule 411 forbids. It also assumes ownership, which is the disputed point.

**Step 4 — Conclusion**
Option D is correct because the testimony is relevant to ownership or responsibility, which is a permissible purpose under Rule 411.
- A fails because the witness testifies from personal knowledge of the sale, not about the contents of the document.
- B fails because insurance is admissible when offered for a purpose other than negligence, and ownership and control are at issue here.
- C fails because it relies on the prohibited inference that insurance affects how carefully a person acts.

Final Answer Option: D
```
