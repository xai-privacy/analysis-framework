# Question Evidence_191

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nAt a civil trial for slander, the plaintiff showed that the defendant had called the plaintiff a thief. In defense, the defendant called a witness to testify, \"I have been the plaintiff's neighbor for many years, and people in our community generally have said that he is a thief.\" Is the testimony concerning the plaintiff's reputation in the community admissible?\n\nOptions:\nA. No, because character is an essential element of the defense, and proof must be made by specific instances of conduct.\nB. Yes, to prove that the plaintiff is a thief, and to reduce or refute the damages claimed.\nC. Yes, to prove that the plaintiff is a thief, but not on the issue of damages.\nD. Yes, to reduce or refute the damages claimed, but not to prove that the plaintiff is a thief.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**

In a civil slander action, the defendant calls a neighbor to testify that the plaintiff has a community reputation as a thief. The question is whether that reputation evidence is admissible, and if so, for what purpose: to prove the truth of the accusation, to reduce damages, or both. The governing area is the law of evidence, specifically character evidence and the hearsay exception for reputation.

**Step 2 – Rule**

- Character evidence is generally inadmissible in a civil case to prove that a person acted in conformity with that character on a particular occasion (FRE 404(a)). The civil exceptions are narrow.
- When character is an essential element of a claim or defense, it may be proved by reputation, opinion, or specific instances (FRE 405(b)). The element must be one that the law makes dispositive, not merely circumstantial evidence of conduct.
- Reputation concerning character is a hearsay exception (FRE 803(21)).
- In defamation, the plaintiff's reputation is directly at issue on damages. The harm is injury to reputation, so the defendant may show that the plaintiff's reputation was already bad. This evidence is offered in mitigation, not as proof of the underlying act.
- Truth is a complete defense. It requires proof that the plaintiff actually committed the act, such as theft, and that is a question of conduct.

**Step 3 – Application**

- **Damages.** The plaintiff claims injury to reputation. Testimony from a long-time neighbor that the plaintiff was already generally regarded as a thief goes to the value of the reputation allegedly harmed. It is relevant, and it is admissible under 803(21). This purpose is satisfied.
- **Truth.** To prove the plaintiff is a thief by showing others think he is one would use reputation as propensity evidence. The defense of truth turns on whether the plaintiff actually stole, which is conduct. Character is not itself an element of that defense. Reputation evidence therefore cannot be used to prove the truth of the accusation. This purpose is not satisfied.
- **Method of proof.** Even if character were an essential element, FRE 405(b) would allow reputation testimony, so the claim that only specific instances are allowed is incorrect.

**Step 4 – Conclusion**

The testimony is admissible only on damages, to reduce or refute the harm claimed, and not to prove that the plaintiff actually is a thief. That makes D correct.

- **A** is wrong. Even where character is an essential element, reputation testimony is allowed under FRE 405(b), so proof is not limited to specific instances. Character is also not an essential element of the truth defense here.
- **B** is wrong. It allows the reputation evidence to prove the plaintiff is a thief, which is forbidden propensity use.
- **C** is wrong. It gets both purposes backwards, permitting the improper use and denying the proper one.

Final Answer Option: D
```
