# Question Evidence_067

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant was prosecuted for armed robbery. At trial, the defendant testified on his own behalf, denying that he had committed the robbery. On cross-examination, the prosecutor intends to ask the defendant whether he had been convicted of burglary six years earlier. The question concerning the burglary conviction is\n\nOptions:\nA. proper, if the court finds that the probative value for impeachment outweighs the prejudice to the defendant.\nB. proper, because the prosecutor is entitled to make this inquiry as a matter of right.\nC. improper, because burglary does not involve dishonesty or false statement.\nD. improper, because the conviction must be proved by court record, not by question on cross-examination.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This question turns on FRE 609 (impeachment by prior conviction).

**Rule 609(a)(1):** A felony conviction (punishable by more than one year) is admissible to impeach a witness. When the witness is the criminal defendant, the court must find that probative value outweighs prejudicial effect to the defendant. For other witnesses, the balancing test is the more lenient Rule 403 standard.

**Rule 609(a)(2):** Crimes involving dishonesty or false statement are admissible regardless of punishment, with no balancing. Burglary is not a crimen falsi offense, so it does not qualify under this subsection.

**Rule 609(b):** If more than 10 years have passed since conviction or release, a stricter test applies. Here the conviction was six years ago, so this limit does not apply.

Burglary is a felony, so it is admissible under 609(a)(1) only if the court finds that probative value outweighs prejudice to the defendant. That matches option A.

- **B** is wrong because the inquiry is not a matter of right; the court must balance.
- **C** is wrong because a felony need not involve dishonesty to be admissible under 609(a)(1).
- **D** is wrong because a conviction may be elicited on cross-examination, and the record is needed only if the witness denies it.

Final Answer Option: A
```
