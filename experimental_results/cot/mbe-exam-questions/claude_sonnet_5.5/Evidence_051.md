# Question Evidence_051

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant, who was charged with the crime of assaulting the plaintiff, admitted striking the plaintiff but claimed to have acted in self-defense when he was attacked by the plaintiff, who was drunk and belligerent after a football game. The defendant's friend was called to testify that the plaintiff had a reputation among the people with whom he lived and worked for lawbreaking and frequently engaging in brawls. The trial judge should rule the testimony\n\nOptions:\nA. admissible to support the defendant's theory of self-defense, touching on whether the defendant or the plaintiff was the aggressor.\nB. admissible if the friend testifies further as to specific acts of misconduct on the plaintiff's part of which the friend has personal knowledge.\nC. inadmissible on the question of the defendant's guilt because the defendant, not the plaintiff, is on trial.\nD. inadmissible, because the friend failed to lay a proper foundation.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
In a criminal assault prosecution where the defendant claims self-defense, may a defense witness testify to the alleged victim's reputation for lawbreaking and brawling to show who was the aggressor? This is a question of character evidence under the Federal Rules of Evidence (FRE 404 and 405).

**Step 2 – Rule**
- FRE 404(a)(1) generally bars character evidence offered to prove conduct on a particular occasion.
- FRE 404(a)(2)(B) is an exception. In a criminal case, the accused may offer evidence of a pertinent trait of the alleged victim. Violence or aggressiveness is pertinent when self-defense is claimed.
- FRE 405(a) allows proof of character by reputation or opinion testimony. Specific instances of conduct are not allowed on direct examination. They may be used only on cross-examination.
- The foundation for reputation testimony is that the witness knows the person's reputation in the relevant community, such as where the person lives or works.
- Opening the door lets the prosecution rebut with evidence of the defendant's same trait (404(a)(2)(B)(ii)).

**Step 3 – Application**
- The defendant is the accused in a criminal case and claims self-defense. He asserts that the plaintiff, who is the alleged victim, was the aggressor. The victim's violent or quarrelsome character is therefore pertinent under 404(a)(2)(B).
- The testimony is in the proper form, reputation. The friend testified to the plaintiff's reputation among the people with whom he lived and worked. That is the community foundation the rules require.
- The "frequently engaging in brawls" portion goes directly to a trait for violence. The "lawbreaking" language is broader than the pertinent trait, but the brawling reputation is clearly relevant, and the testimony is not excluded as a whole.
- The testimony does not include specific acts, which would be improper on direct examination.
- The fact that the defendant, not the plaintiff, is on trial does not bar the evidence. The rule exists precisely to let the accused offer victim character evidence.

**Step 4 – Conclusion**
- **A is correct.** The evidence is admissible reputation testimony about a pertinent trait of the victim, and it bears on who was the aggressor.
- **B is wrong.** Specific acts of misconduct are not allowed on direct examination to prove character. FRE 405(a) permits them only on cross-examination.
- **C is wrong.** Under 404(a)(2)(B), the accused may offer the victim's pertinent character trait even though the accused is the one on trial.
- **D is wrong.** The friend identified the relevant community, the people with whom the plaintiff lived and worked, so the foundation is adequate.

Final Answer Option: A
```
