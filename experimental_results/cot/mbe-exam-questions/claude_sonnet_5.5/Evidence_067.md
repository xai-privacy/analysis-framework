# Question Evidence_067

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant was prosecuted for armed robbery. At trial, the defendant testified on his own behalf, denying that he had committed the robbery. On cross-examination, the prosecutor intends to ask the defendant whether he had been convicted of burglary six years earlier. The question concerning the burglary conviction is\n\nOptions:\nA. proper, if the court finds that the probative value for impeachment outweighs the prejudice to the defendant.\nB. proper, because the prosecutor is entitled to make this inquiry as a matter of right.\nC. improper, because burglary does not involve dishonesty or false statement.\nD. improper, because the conviction must be proved by court record, not by question on cross-examination.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**

The question is whether the prosecutor may impeach a testifying criminal defendant on cross-examination with a six-year-old burglary conviction. This is an Evidence question under impeachment by prior conviction, Federal Rule of Evidence 609.

**Step 2 – Rule**

- **FRE 609(a)(1):** A conviction for a crime punishable by death or imprisonment of more than one year (a felony) may be used to attack a witness's character for truthfulness.
  - If the witness is a criminal defendant, the evidence is admissible only if the court determines that its probative value outweighs its prejudicial effect to the defendant.
  - For other witnesses, Rule 403 balancing applies, with a more lenient standard favoring admission.
- **FRE 609(a)(2):** Any crime, felony or misdemeanor, involving a dishonest act or false statement is automatically admissible, with no balancing.
- **FRE 609(b):** If more than 10 years have passed since the conviction or release from confinement, whichever is later, the conviction is admissible only if its probative value substantially outweighs its prejudicial effect and notice is given.
- **Method of proof:** The conviction may be elicited on cross-examination. If the witness denies it, it may be proved by public record.

**Step 3 – Application**

- Burglary is ordinarily a felony, so it falls under Rule 609(a)(1). It is not a crime of dishonesty or false statement under 609(a)(2), so admission is not automatic.
- The defendant testified, so his credibility is at issue and impeachment is available.
- The conviction is six years old, within the 10-year limit, so the stricter 609(b) test does not apply.
- Because the witness is the criminal defendant, the court must find that probative value outweighs prejudice to him. The prosecutor therefore has no absolute right to ask the question.
- Asking about the conviction on cross-examination is a permissible method. Proof by court record is needed only if the defendant denies it.

**Step 4 – Conclusion**

- **A is correct.** It states the Rule 609(a)(1) standard for a criminal defendant: the question is proper if probative value outweighs prejudice to him.
- **B is incorrect.** There is no right of inquiry as a matter of course. Balancing is required for this felony conviction.
- **C is incorrect.** Burglary is not a crime of dishonesty, but it is still admissible under 609(a)(1) as a felony. Dishonesty matters only for 609(a)(2) and for misdemeanors.
- **D is incorrect.** Prior convictions may be elicited on cross-examination. A record is needed only if the witness denies the conviction.

Final Answer Option: A
```
