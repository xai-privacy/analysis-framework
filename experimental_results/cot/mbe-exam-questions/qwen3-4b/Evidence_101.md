# Question Evidence_101

## Exact prompt received by the model

```text
<|im_start|>user
You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.

Step 1 — Issue
State the precise legal question raised by the facts and identify the governing area of law.

Step 2 — Rule
State the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.

Step 3 — Application
Map the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.

Step 4 — Conclusion
Explain why the correct option follows from your element-by-element analysis and why each remaining option fails.

Question:
At the defendant's trial for stealing an automobile, the defendant called a character witness who testified that the defendant had an excellent reputation for honesty. In rebuttal, the prosecutor calls another witness to testify that he recently saw the defendant cheat on a college examination. The prosecution witness's testimony should be

Options:
A. admitted, because the defendant has "opened the door" to the prosecutor's proof of bad character evidence.
B. admitted, because the cheating involves "dishonesty or false statement."
C. excluded, because it has no probative value on any issue in the case.
D. excluded, because the defendant's cheating can be inquired into only on cross-examination of the defendant's witness.

Provide your explanation following the exact headings above and end with:
Final Answer Option: <A, B, C, D>
<|im_end|>
<|im_start|>assistant
<think>

</think>


```

## Model response

```text
**Step 1 — Issue**  
The legal question is whether the prosecution witness's testimony about the defendant cheating on a college examination is admissible as evidence of the defendant's character for dishonesty during the trial for stealing an automobile. The issue involves the admissibility of evidence of a defendant's bad character under the rules of evidence, particularly under the Federal Rules of Evidence (FRE) and the relevant principles of character evidence.

**Step 2 — Rule**  
Under the Federal Rules of Evidence, specifically FRE 608 and 609, evidence of a person's character or conduct is admissible to prove that the person acted in accordance with that character or conduct on a particular occasion. However, the admissibility of such evidence is subject to the following rules:

- **FRE 608(a)**: A person's character may be proved by evidence of his conduct in any matter, and the court may admit evidence of a person's character for truthfulness or for dishonesty, if the evidence is relevant to the case.
- **FRE 609**: Evidence of a person's character for truthfulness or for dishonesty may be given in the form of a prior consistent statement or a prior inconsistent statement, but only if the statement is relevant to the case.
- **FRE 403**: Evidence that is not relevant, or that is more prejudicial than probative, is excluded.

Additionally, **FRE 613** prohibits the use of a character witness to prove the character of the defendant for the purpose of proving that the defendant acted in accordance with that character on a particular occasion.

**Step 3 — Application**  
The facts of the case are as follows:

- The defendant was on trial for stealing an automobile.
- The defendant called a character witness who testified that the defendant had an excellent reputation for honesty.
- In rebuttal, the prosecutor called another witness to testify that he recently saw the defendant cheat on a college examination.
- The question is whether this testimony is admissible.

**Analysis:**

- The prosecution witness's testimony is about the defendant's conduct (cheating on a college examination), which is relevant to the issue of the defendant's character for dishonesty.
- The defendant called a character witness, which may have opened the door for the prosecution to introduce evidence of the defendant's bad character (FRE 608(b) and 1003).
- However, the admissibility of the testimony is also subject to FRE 403, which requires that the evidence be relevant and not more prejudicial than probative.
- The testimony about cheating is relevant to the issue of the defendant's character for dishonesty, which is a key issue in the case.
- The testimony is not inherently prejudicial, as it is relevant to the defendant's character for dishonesty.
- The testimony is not a character witness's testimony (FRE 613), but rather a witness testifying about the defendant's conduct.
- Therefore, the testimony is admissible under FRE 608 and 609, as it is relevant and not excluded by FRE 403.

**Step 4 — Conclusion**  
The prosecution witness's testimony about the defendant cheating on a college examination is admissible because it is relevant to the issue of the defendant's character for dishonesty. The testimony is not excluded by FRE 403, as it is not more prejudicial than probative. The fact that the defendant called a character witness does not automatically exclude the prosecution's rebuttal evidence, as the admissibility of such evidence is not automatically defeated by the defendant's opening statement. The correct answer is the one that states that the testimony is admissible because it is relevant and not excluded by the rules of evidence.

Final Answer Option: <B>
```
