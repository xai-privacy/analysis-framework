# Question Evidence_050

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant, who was charged with the crime of assaulting the plaintiff, admitted striking the plaintiff but claimed to have acted in self-defense when he was attacked by the the plaintiff, who was drunk and belligerent after a football game. On cross-examination of the defendant's employer, the state's attorney asked the employer if he had heard that the defendant often engaged in fights and brawls. The trial judge should rule the question\n\nOptions:\nA. not objectionable, because evidence of the defendant's previous fights and brawls may be used to prove his guilt.\nB. not objectionable, because it tests the employer's knowledge of the defendant's reputation.\nC. objectionable, because it seeks to put into evidence separate, unrelated offenses.\nD. objectionable, because no specific time or incidents are specified and inquired about.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether, in a criminal assault prosecution, the prosecutor may ask the defendant's employer, on cross-examination, "Have you heard that the defendant often engaged in fights and brawls?" The employer is presumably a character witness who testified to the defendant's good character, such as peacefulness. The governing area is evidence, specifically character evidence and the cross-examination of character witnesses (FRE 404(a)(2)(A), 405(a), 608).

**Step 2 – Rule**
- A criminal defendant may offer pertinent character evidence, here peacefulness, through reputation or opinion testimony. This opens the door to rebuttal by the prosecution.
- On cross-examination of a character witness, the prosecutor may inquire into relevant specific instances of conduct (FRE 405(a)). The usual form is "Have you heard…?" for a reputation witness or "Did you know…?" for an opinion witness.
- The purpose is to test the witness's knowledge, the basis for the opinion, and the credibility of the testimony. It is not to prove substantively that the defendant acted in conformity with the character trait.
- Requirements: the prosecutor needs a good-faith basis for the question, the trait must be relevant to the pertinent trait the witness addressed, and the court may limit the questioning under Rule 403. The question need not give exact dates or detailed incidents.
- Extrinsic evidence of the specific acts is not allowed. The prosecutor is bound by the witness's answer.

**Step 3 – Application**
- The defendant claims self-defense, so his character for peacefulness or violence is pertinent. By calling the employer to vouch for his character, he opened the door.
- The question "Have you heard that the defendant often engaged in fights and brawls?" is the classic "have you heard" form. It is relevant to the pertinent trait (violence) and tests whether the employer really knows the defendant's reputation.
- The question is not offered as substantive proof of guilt. It is proper impeachment of the character witness, and the jury would receive a limiting instruction.
- Rule 405(a) expressly allows inquiry into specific instances on cross, so the "separate, unrelated offenses" objection fails.
- The question does not need to specify time or particular incidents. The only requirement is a good-faith basis, and the facts do not suggest its absence.

**Step 4 – Conclusion**
The question is proper because it tests the employer's knowledge of the defendant's reputation, so **B** is correct.

- **A** is wrong because the prior fights cannot be used substantively to prove guilt. They are admissible only to test the character witness.
- **C** is wrong because Rule 405(a) permits inquiry into specific instances on cross-examination of a character witness, even if they would be inadmissible as direct proof.
- **D** is wrong because no specific time or incident need be identified. A good-faith basis is what is required.

Final Answer Option: B
```
