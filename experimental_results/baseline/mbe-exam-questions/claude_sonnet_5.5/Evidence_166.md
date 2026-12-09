# Question Evidence_166

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA passenger is suing a defendant for injuries suffered in the crash of a small airplane, alleging that the defendant had owned the plane and negligently failed to have it properly maintained. The defendant has asserted in defense that he never owned the plane or had any responsibility to maintain it. At trial, the passenger calls a witness to testify that the witness had sold to the defendant a liability insurance policy on the plane. The testimony of the witness is\n\nOptions:\nA. inadmissible, because the policy itself is required under the original document rule.\nB. inadmissible, because of the rule against proof of insurance where insurance is not itself at issue.\nC. admissible to show that the defendant had little motivation to invest money in maintenance of the airplane.\nD. admissible as some evidence of the defendant's ownership of or responsibility for the airplane.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a Federal Rule of Evidence 411 question. Rule 411 bars evidence of liability insurance to prove that a person acted negligently or wrongfully. It does allow such evidence for other purposes, including proof of ownership or control, if those are disputed.

Here the defendant denies owning the plane or having any duty to maintain it, so ownership and control are genuinely contested. The witness's testimony that he sold the defendant a liability policy on the plane tends to show the defendant owned or was responsible for it. That is a permissible non-negligence purpose.

Option A is wrong. The original document rule (best evidence) applies when a witness testifies to the contents of a writing. The witness is testifying to a sale he personally made, which proves a transaction and not the policy's terms.

Option B is wrong. Rule 411 excludes insurance only when it is offered to show negligence. It does not apply when the evidence goes to a disputed issue such as ownership or control.

Option C is wrong. It argues that insurance made the defendant less motivated to maintain the plane, which is the forbidden inference of negligence from insurance.

Option D is correct. The testimony is admissible as some evidence of ownership or responsibility, and ownership is disputed.

Final Answer Option: D
```
