# Question Evidence_016

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant is tried for armed robbery of a bank. On cross-examination of the defendant, the prosecutor asks him whether he was convicted of tax fraud the previous year. The question is\n\nOptions:\nA. proper to show that the defendant is inclined to lie.\nB. proper to show that the defendant is inclined to steal money.\nC. improper, because the conviction has insufficient similarity to the crime charged.\nD. improper, because the probative value of evidence is outweighed by the danger of unfair prejudice.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether the prosecutor may impeach a testifying criminal defendant with a prior conviction for tax fraud, which is a crime involving dishonesty or false statement. The governing area is the law of evidence: impeachment by prior conviction under FRE 609 and character evidence under FRE 404(b).

**Step 2 — Rule**

- **FRE 609(a)(2):** A conviction for any crime, felony or misdemeanor, must be admitted to attack a witness's character for truthfulness if establishing the elements required proof or admission of a dishonest act or false statement. The court has no discretion to exclude it, and the Rule 403 balancing does not apply.
- **FRE 609(a)(1):** Other felony convictions are admitted subject to Rule 403 balancing. For a criminal defendant, the probative value must outweigh the prejudicial effect, which is a stricter standard.
- **FRE 609(b):** If more than 10 years have passed since conviction or release, a stricter test applies.
- **Purpose:** Impeachment convictions are admissible only to show a propensity for untruthfulness. They may not be used to show the defendant has a propensity to commit the charged crime (FRE 404(b)).
- Similarity between the prior crime and the charged crime is relevant only to the Rule 403 balancing under 609(a)(1). It is not an independent requirement.

**Step 3 — Application**

- The defendant testified, so his credibility is at issue.
- Tax fraud has fraud, a dishonest act, as an element, so it falls under 609(a)(2).
- The conviction was last year, so the 10-year limit is not a problem.
- Because 609(a)(2) applies, admission is automatic, and no 403 balancing is permitted. This defeats option D.
- Similarity to the charged crime is irrelevant, because the tax fraud is not like armed robbery and no similarity is required in any event. This defeats option C.
- The conviction is relevant to show that the defendant is inclined to lie, which satisfies the permitted purpose (option A).
- Using it to show that he is inclined to steal money is propensity use, which is prohibited (option B). Tax fraud is also not clearly a theft offense.

**Step 4 — Conclusion**

Option A is correct because a conviction for a crime of dishonesty is admissible under 609(a)(2) to impeach the defendant's truthfulness. Option B fails because it asks the jury to draw a forbidden propensity inference. Option C fails because there is no similarity requirement, and dissimilarity actually reduces the risk of prejudice. Option D fails because 609(a)(2) convictions are not subject to Rule 403 balancing.

Final Answer Option: A
```
