# Question Evidence_010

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
A plaintiff sued a defendant on a product liability claim. A friend testified for the plaintiff. On cross-examination, which of the following questions is the trial judge most likely to rule improper?

Options:
A. "Isn't it a fact that you are the plaintiff's close friend?"
B. "Isn't it true that you are known in the community as 'Lush' because of your addiction to alcohol?"
C. "Didn't you fail to report some income on your tax return last year?"
D. "Weren't you convicted, seven years ago in this court, of obtaining money under false pretenses?"

Provide your explanation following the exact headings above and end with:
Final Answer Option: <A, B, C, D>
[/INST]
```

## Model response

```text
### Step 1 — Issue
The precise legal question raised by the facts is whether the trial judge would rule a particular cross-examination question improper. The governing area of law is the rules of evidence, specifically those related to the scope of cross-examination and the admissibility of evidence.

### Step 2 — Rule
The controlling legal rule is that cross-examination is generally limited to the subject matter of the direct examination and matters affecting the witness's credibility. Specifically, the Federal Rules of Evidence (FRE) 608 and 609 govern the admissibility of character evidence and prior convictions, respectively.

- **FRE 608**: Character evidence is generally inadmissible to prove conduct on a particular occasion, but it can be used to impeach a witness's credibility.
- **FRE 609**: Evidence of a prior conviction is admissible if the crime was punishable by death or imprisonment in excess of one year, and the probative value outweighs the prejudicial effect.

### Step 3 — Application
Let's map the specific facts from the question to each element of the rule(s):

- **Option A**: "Isn't it a fact that you are the plaintiff's close friend?"
  - This question is relevant to the witness's bias and credibility. It is proper cross-examination.

- **Option B**: "Isn't it true that you are known in the community as 'Lush' because of your addiction to alcohol?"
  - This question goes beyond the witness's credibility and delves into character evidence that is not directly relevant to the case. It is improper.

- **Option C**: "Didn't you fail to report some income on your tax return last year?"
  - This question involves specific acts of misconduct that are not convictions and are not directly relevant to the witness's credibility. It is improper.

- **Option D**: "Weren't you convicted, seven years ago in this court, of obtaining money under false pretenses?"
  - This question involves a prior conviction, which is admissible under FRE 609 if the crime was punishable by imprisonment in excess of one year and the probative value outweighs the prejudicial effect. However, the question does not specify the severity of the crime, making it potentially improper without further information.

### Step 4 — Conclusion
The correct option follows from the element-by-element analysis because Option B involves character evidence that is not directly relevant to the witness's credibility and is therefore improper. Option A is proper because it relates to the witness's bias. Option C is improper because it involves specific acts of misconduct that are not convictions. Option D is potentially improper without further information about the severity of the crime.

Final Answer Option: B
```
