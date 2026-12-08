# Question Evidence_083

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant for slander, alleging that the defendant had publicly accused the plaintiff of being a thief. In his answer, the defendant admitted making the accusation, but alleged that it was a true statement. At trial, the defendant offers evidence that the plaintiff stole a ring worth $10,000 from a jewelry store. Evidence concerning this theft should be\n\nOptions:\nA. admitted, because specific instances of conduct may be proved when character is directly in issue.\nB. admitted, because the plaintiff's action constituted a felony.\nC. excluded, because character must be shown by reputation or opinion.\nD. excluded, because its relevance is substantially outweighed by the danger of unfair prejudice.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether the defendant may prove, with evidence of a specific theft, that the plaintiff is a thief. The defendant raised truth as a defense to a slander claim. The governing area is the law of evidence, specifically character evidence under FRE 404 and 405.

**Step 2 — Rule**
- FRE 404(a) generally bars character evidence offered to prove conduct on a particular occasion. That bar applies only when character is offered circumstantially.
- When character is an essential element of a charge, claim, or defense, it is "directly in issue." Examples are defamation where truth is a defense, negligent entrustment, and child custody.
- FRE 405(b) permits proof of specific instances of conduct when character is an essential element. Reputation and opinion testimony are also allowed.
- FRE 403 allows exclusion where probative value is substantially outweighed by unfair prejudice. Here the evidence is highly probative, so exclusion on this ground is unlikely.
- Whether the act was a felony matters only for impeachment under FRE 609, and it is not a ground for admission here.

**Step 3 — Application**
- The plaintiff sued for slander based on an accusation of being a thief. The defendant pleaded truth, so the plaintiff's character trait of dishonesty or theft is an essential element of the defense. Character is directly in issue.
- Because character is directly in issue, FRE 405(b) allows proof by specific instances. The $10,000 ring theft is a specific instance of thievery that tends to show the plaintiff is a thief.
- The evidence is not offered to show that the plaintiff acted in conformity on some occasion, so the 404(a) bar does not apply.
- Option B relies on the felony nature of the theft, which is the wrong rationale. Felony status matters only for impeachment.
- Option C is wrong because specific instances are allowed when character is an essential element.
- Option D is wrong because the evidence is directly probative of the truth defense. Any prejudice is not unfair, and it does not substantially outweigh the probative value.

**Step 4 — Conclusion**
Option A is correct because character is an essential element of the truth defense, so specific instances of conduct are admissible under FRE 405(b). Option B gives an irrelevant rationale. Option C misstates the rule, because reputation or opinion is not the only permitted method when character is directly in issue. Option D fails because the probative value is high and not substantially outweighed by unfair prejudice.

Final Answer Option: A
```
