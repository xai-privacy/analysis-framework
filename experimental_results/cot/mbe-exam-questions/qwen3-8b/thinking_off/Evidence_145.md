# Question Evidence_145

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
A plaintiff sued a defendant for breach of a commercial contract in which the defendant had agreed to sell the plaintiff all of the plaintiff's requirements for widgets. The plaintiff called an expert witness to testify as to damages. The defendant seeks to show that the expert witness had provided false testimony as a witness in his own divorce proceedings. This evidence should be

Options:
A. admitted only if elicited from the expert witness on cross-examination.
B. admitted only if the false testimony is established by clear and convincing extrinsic evidence.
C. excluded, because it is impeachment on a collateral issue.
D. excluded, because it is improper character evidence.

Provide your explanation following the exact headings above and end with:
Final Answer Option: <A, B, C, D>
<|im_end|>
<|im_start|>assistant
<think>

</think>


```

## Model response

```text
### Step 1 — Issue  
The legal question raised by the facts is whether the defendant's attempt to introduce evidence of a witness's false testimony from a prior divorce proceeding is admissible in a breach of contract action. This involves the admissibility of impeachment evidence under the rules of evidence, particularly Rule 613 of the Federal Rules of Evidence or the equivalent state rule.

### Step 2 — Rule  
Under the Federal Rules of Evidence (Rule 613), a witness may be impeached by showing that they have given false testimony in a prior proceeding. However, the impeachment must be based on evidence that the witness has given false testimony in another proceeding. The evidence of the prior false testimony must be introduced through the witness or through other evidence, and the impeachment is limited to the credibility of the witness in the current proceeding. Additionally, under Rule 608, character evidence is generally not admissible to attack or support credibility unless based on specific instances of conduct.

### Step 3 — Application  
In this case, the defendant seeks to introduce evidence that the plaintiff's expert witness provided false testimony in a prior divorce proceeding. This is not a "specific instance of conduct" under Rule 608, but rather a prior proceeding where the witness gave false testimony. Therefore, the defendant may attempt to impeach the credibility of the expert witness by showing that the witness has given false testimony in another proceeding. However, the admissibility of such evidence is limited to the impeachment of the witness's credibility in the current proceeding. The evidence of the prior false testimony must be introduced through the witness or through other evidence, and the impeachment is limited to the credibility of the witness in the current case. The fact that the prior testimony was in a divorce proceeding (a collateral issue) does not necessarily exclude the impeachment, but the evidence must be relevant and admissible under the rules of evidence.

### Step 4 — Conclusion  
Option B states that the evidence should be admitted only if the false testimony is established by clear and convincing extrinsic evidence. This aligns with the requirement that the prior false testimony must be shown through reliable evidence, not merely by the defendant's assertion. The other options are incorrect:  
- Option A is incorrect because the evidence is not limited to cross-examination.  
- Option C is incorrect because the impeachment of credibility is not excluded merely because the prior testimony was on a collateral issue.  
- Option D is incorrect because the evidence is not character evidence but rather impeachment of credibility based on prior false testimony.  

Final Answer Option: **B**
```
