# Question Evidence_067

## Exact prompt received by the model

```text
<s>[SYSTEM_PROMPT]You are Mistral-Small-24B-Instruct-2501, a Large Language Model (LLM) created by Mistral AI, a French startup headquartered in Paris.

Your knowledge base was last updated on 2023-10-01.
The current date is 2026-11-29.

When you're not sure about some information, you say that you don't have the information and don't make up anything.
If the user's question is not clear, ambiguous, or does not provide enough context for you to accurately answer the question, you do not try to answer it right away and you rather ask the user to clarify their request (e.g. "What are some good restaurants around me?" => "Where are you?" or "When is the next flight to Tokyo" => "Where do you travel from?").
You are always very attentive to dates, in particular you try to resolve dates (e.g. "yesterday" is 2026-11-28) and when asked about information at specific dates, you discard information that is at another date.
You follow these instructions in all languages, and always respond to the user in the language they use or request.[/SYSTEM_PROMPT][INST]You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.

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
[/INST]
```

## Model response

```text
### Step 1 — Issue
The precise legal question raised by the facts is whether the prosecutor can cross-examine the defendant about a prior conviction for burglary to impeach the defendant's credibility. The governing area of law is the rules of evidence, specifically those related to impeachment by prior convictions.

### Step 2 — Rule
The controlling legal rule is that a prior conviction can be used to impeach a witness's credibility if:
1. The conviction is for a crime involving dishonesty or false statement.
2. The probative value of the conviction for impeachment purposes outweighs the prejudice to the defendant.

### Step 3 — Application
1. **Crime Involving Dishonesty or False Statement**:
   - Burglary generally does not involve dishonesty or false statement. Therefore, this element is not satisfied.

2. **Probative Value vs. Prejudice**:
   - Even if the conviction were for a crime involving dishonesty or false statement, the court would still need to determine if the probative value outweighs the prejudice. This element is not directly addressed in the question but is relevant if the first element were satisfied.

### Step 4 — Conclusion
The correct option follows from the element-by-element analysis because burglary does not involve dishonesty or false statement, which is a required element for impeachment by prior conviction. Therefore, the question concerning the burglary conviction is improper.

- **Option A**: Incorrect because the conviction for burglary does not involve dishonesty or false statement, so there is no probative value for impeachment.
- **Option B**: Incorrect because the prosecutor is not entitled to make this inquiry as a matter of right; the conviction must involve dishonesty or false statement.
- **Option C**: Correct because burglary does not involve dishonesty or false statement, making the conviction improper for impeachment purposes.
- **Option D**: Incorrect because the method of proving the conviction (by court record or question on cross-examination) is not the primary issue; the type of crime is.

Final Answer Option: C
```
