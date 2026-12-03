# Question Evidence_016

## Exact prompt received by the model

```text
<s>[INST]You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.

Step 1 — Issue
State the precise legal question raised by the facts and identify the governing area of law.

Step 2 — Rule
State the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.

Step 3 — Application
Map the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.

Step 4 — Conclusion
Explain why the correct option follows from your element-by-element analysis and why each remaining option fails.

Question:
A defendant is tried for armed robbery of a bank. On cross-examination of the defendant, the prosecutor asks him whether he was convicted of tax fraud the previous year. The question is

Options:
A. proper to show that the defendant is inclined to lie.
B. proper to show that the defendant is inclined to steal money.
C. improper, because the conviction has insufficient similarity to the crime charged.
D. improper, because the probative value of evidence is outweighed by the danger of unfair prejudice.

Provide your explanation following the exact headings above and end with:
Final Answer Option: <A, B, C, D>
[/INST]
```

## Model response

```text
### Step 1 — Issue
The precise legal question raised by the facts is whether the prosecutor's question about the defendant's prior conviction for tax fraud is admissible during the cross-examination in an armed robbery trial. The governing area of law is the rules of evidence, specifically those related to the admissibility of prior convictions and the balancing of probative value against prejudicial effect.

### Step 2 — Rule
The controlling legal rule is found in the Federal Rules of Evidence, specifically Rule 609, which governs the admissibility of evidence of a criminal conviction for impeachment purposes. Rule 609(a) states that evidence of a prior conviction is admissible if the crime was punishable by death or imprisonment in excess of one year, and the court determines that the probative value of admitting this evidence outweighs its prejudicial effect to the defendant. Additionally, Rule 403 of the Federal Rules of Evidence states that relevant evidence may be excluded if its probative value is substantially outweighed by the danger of unfair prejudice, confusion of the issues, or misleading the jury, or by considerations of undue delay, waste of time, or needless presentation of cumulative evidence.

### Step 3 — Application
1. **Rule 609(a) Application**:
   - The defendant was convicted of tax fraud, which is a crime punishable by imprisonment in excess of one year.
   - The court must determine if the probative value of the conviction outweighs its prejudicial effect.

2. **Rule 403 Application**:
   - The probative value of the tax fraud conviction to show the defendant's inclination to lie is minimal.
   - The prejudicial effect of the conviction is high, as it may lead the jury to believe the defendant is generally dishonest or inclined to commit crimes involving money.

### Step 4 — Conclusion
The correct option follows from the element-by-element analysis because the probative value of the tax fraud conviction to show the defendant's inclination to lie is outweighed by the danger of unfair prejudice. The conviction does not directly relate to the defendant's propensity to commit armed robbery or to lie under oath. Therefore, the question is improper under Rule 403.

- **Option A**: Incorrect because the tax fraud conviction does not directly show an inclination to lie.
- **Option B**: Incorrect because the tax fraud conviction does not show an inclination to steal money in the context of armed robbery.
- **Option C**: Incorrect because the similarity of the crimes is not the primary issue; the probative value versus prejudicial effect is.
- **Option D**: Correct because the probative value of the evidence is outweighed by the danger of unfair prejudice.

Final Answer Option: D
```
