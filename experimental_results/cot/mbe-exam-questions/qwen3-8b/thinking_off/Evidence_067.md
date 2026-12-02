# Question Evidence_067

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
A defendant was prosecuted for armed robbery. At trial, the defendant testified on his own behalf, denying that he had committed the robbery. On cross-examination, the prosecutor intends to ask the defendant whether he had been convicted of burglary six years earlier. The question concerning the burglary conviction is

Options:
A. proper, if the court finds that the probative value for impeachment outweighs the prejudice to the defendant.
B. proper, because the prosecutor is entitled to make this inquiry as a matter of right.
C. improper, because burglary does not involve dishonesty or false statement.
D. improper, because the conviction must be proved by court record, not by question on cross-examination.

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
The legal question raised by the facts is whether the prosecutor may, on cross-examination, ask the defendant whether he had been previously convicted of burglary. This involves the application of the rules governing the admissibility of prior criminal convictions for impeachment purposes under the Federal Rules of Evidence, or analogous state rules.

---

### Step 2 — Rule  
Under the Federal Rules of Evidence (Rule 609), a prior criminal conviction may be used to impeach a witness’s credibility if the conviction involves dishonesty or false statement. The rule also provides that the court must determine whether the probative value of the conviction for impeachment outweighs its prejudicial effect. Additionally, the conviction must be proven by a court record, not merely by the testimony of the opposing party.

Some states have similar rules, often under their own rules of evidence, which may mirror or differ slightly from the federal standard.

---

### Step 3 — Application  
In this case, the defendant is a witness for the defense, testifying that he did not commit the robbery. The prosecutor seeks to ask him about a prior burglary conviction. 

- **Relevance**: Burglary typically involves dishonesty or false statement, as it involves unlawful entry with intent to commit a crime, which is a dishonest act.
- **Impeachment**: The prior conviction is relevant to the defendant’s credibility, as it may suggest a pattern of dishonest behavior.
- **Probative Value vs. Prejudice**: The court must determine whether the probative value of the conviction for impeachment outweighs the risk of prejudice. This is a balancing test.
- **Proof of Conviction**: The conviction must be proven by a court record, not merely by the prosecutor’s question. The question itself does not prove the conviction; the court must admit the record to establish it.

Thus, the question is **proper** if the court finds that the probative value outweighs the prejudice, but the question alone does not prove the conviction.

---

### Step 4 — Conclusion  
Option A is correct because it correctly states that the question is proper if the court finds that the probative value of the prior burglary conviction for impeachment outweighs the prejudice to the defendant. This aligns with the rule that prior convictions involving dishonesty may be used for impeachment, provided the court balances the probative value against prejudice.

Option B is incorrect because the prosecutor does not have an automatic right to ask about prior convictions; the court must determine the admissibility.

Option C is incorrect because burglary does involve dishonesty or false statement, and thus is admissible for impeachment.

Option D is incorrect because the conviction does not need to be proved by court record on cross-examination; the record may be introduced separately if the court finds the question admissible.

Final Answer Option: **A**
```
