# Question Evidence_115

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nIn an automobile negligence action by a plaintiff against a defendant, a bystander testified for the plaintiff. The defendant later called a witness, who testified that the bystander's reputation for truthfulness was bad. On cross-examination of the witness, the plaintiff's counsel asks, \"Isn't it a fact that when you bought your new car last year, you made a false affidavit to escape paying the sales tax?\" This question is\n\nOptions:\nA. proper, because it will indicate the witness's standard of judgment as to reputation for truthfulness.\nB. proper, because it bears on the witness's credibility.\nC. improper, because character cannot be proved by specific instances of conduct.\nD. improper, because one cannot impeach an impeaching witness.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
Can plaintiff's counsel, on cross-examination of a reputation witness who attacked the bystander's truthfulness, ask about the witness's own prior false affidavit to avoid sales tax? The governing area is the law of evidence: impeachment and character evidence, under FRE 607, 608(b), and 405.

**Step 2 — Rule**
- Any party may impeach any witness, including a witness called by the opposing side (FRE 607). There is no rule against impeaching an impeaching witness.
- Under FRE 608(b), a court may allow cross-examination about specific instances of a witness's own conduct if the conduct is probative of the witness's character for truthfulness or untruthfulness. The cross-examiner must have a good-faith basis, and extrinsic evidence is not admissible to prove the act.
- A false affidavit to evade tax is a dishonest act and is probative of untruthfulness.
- The rule against proving character by specific instances applies to direct proof of character. It does not bar cross-examination under 608(b) about the witness's own conduct bearing on truthfulness.
- On cross-examination of a character witness, specific-instance questions may also test the witness's knowledge or standard (FRE 405(a)). Those questions usually concern the person who is the subject of the testimony, not the witness's own misconduct.

**Step 3 — Application**
- The witness testified about the bystander's reputation for untruthfulness, so the witness's own credibility is at issue.
- The question asks about the witness's own act, a false affidavit, which is a crime of dishonesty and bears directly on truthfulness. This satisfies 608(b).
- The question does not concern the bystander. It therefore does not test the witness's knowledge of the bystander's reputation or the witness's standard of judgment about reputation. Option A fails for that reason.
- The question seeks to show that the witness is untruthful and so less believable. This is proper credibility impeachment.
- Option C misapplies the specific-instances rule, because 608(b) expressly permits such cross-examination.
- Option D states a nonexistent rule, because any witness may be impeached.

**Step 4 — Conclusion**
The question is proper because it bears on the witness's own credibility as a witness (Option B). Option A is wrong because the question does not probe the witness's standard for judging the bystander's reputation. Option C is wrong because 608(b) allows specific-instance cross-examination on truthfulness. Option D is wrong because impeaching an impeaching witness is allowed.

Final Answer Option: B
```
