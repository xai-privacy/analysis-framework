# Question Evidence_120

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant for libel. After the plaintiff testified that the defendant wrote to the plaintiff's employer that the plaintiff was a thief, the defendant offers evidence that the plaintiff once stole money from a former employer. The evidence of the plaintiff's prior theft is\n\nOptions:\nA. admissible, as substantive evidence to prove that the plaintiff is a thief.\nB. admissible, but only to impeach the plaintiff's credibility.\nC. inadmissible, because character may not be shown by specific instances of conduct.\nD. inadmissible, because such evidence is more unfairly prejudicial than probative.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether the defendant in a libel action may offer evidence of a specific past theft by the plaintiff. The defendant offers it to show the truth of the statement that the plaintiff is a thief. The governing area is the law of evidence, specifically character evidence (FRE 404, 405) and impeachment (FRE 608).

**Step 2 — Rule**
- Under FRE 404(a), character evidence is generally inadmissible to prove action in conformity. That rule applies when character is used circumstantially.
- Under FRE 405, when character is an essential element of a claim or defense, proof may be made by reputation, opinion, or specific instances of conduct.
- Truth is a defense to libel. When the defamatory statement is that the plaintiff is a thief, the plaintiff's character for honesty is directly at issue, so it is an essential element of the defense. It is not offered circumstantially to show conduct on a particular occasion.
- Under FRE 608(b), specific instances of conduct probative of untruthfulness may be inquired into on cross-examination for impeachment. Extrinsic evidence is barred, and the evidence is not substantive.
- Under FRE 403, relevant evidence may be excluded if its probative value is substantially outweighed by unfair prejudice.

**Step 3 — Application**
- The plaintiff alleges that the defendant libeled him by calling him a thief. The defendant's defense is truth, so whether the plaintiff is a thief is the very matter in dispute.
- Character is therefore an essential element of the defense, and FRE 405(b) allows specific instances of conduct. The prior theft from a former employer is a specific instance that tends to show the plaintiff is a thief.
- The 404(a) bar does not apply because the evidence is not offered to show that the plaintiff acted in conformity on some occasion. The statement itself puts his character in issue.
- The evidence is not limited to impeachment, because it is offered as substantive proof of the truth defense.
- Option D is weak. The evidence is highly probative of the defense, and nothing suggests the prejudice substantially outweighs that value.

**Step 4 — Conclusion**
- **A is correct.** Character is an essential element of the truth defense, so specific instances are admissible as substantive evidence that the plaintiff is a thief.
- **B is incorrect.** The evidence is not limited to impeachment. It also bears directly on the defense.
- **C is incorrect.** Rule 405(b) permits specific instances when character is an essential element.
- **D is incorrect.** The probative value is high, and no substantial unfair prejudice outweighs it.

Final Answer Option: A
```
