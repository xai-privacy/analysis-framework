# Question Evidence_145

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
A plaintiff sued a defendant for breach of a commercial contract in which the defendant had agreed to sell the plaintiff all of the plaintiff's requirements for widgets. The plaintiff called an expert witness to testify as to damages. The defendant seeks to show that the expert witness had provided false testimony as a witness in his own divorce proceedings. This evidence should be

Options:
A. admitted only if elicited from the expert witness on cross-examination.
B. admitted only if the false testimony is established by clear and convincing extrinsic evidence.
C. excluded, because it is impeachment on a collateral issue.
D. excluded, because it is improper character evidence.

Provide your explanation following the exact headings above and end with:
Final Answer Option: <A, B, C, D>
[/INST]
```

## Model response

```text
### Step 1 — Issue
The precise legal question raised by the facts is whether the defendant can introduce evidence that the plaintiff's expert witness provided false testimony in a previous divorce proceeding to impeach the expert's credibility. The governing area of law is the rules of evidence, specifically those related to impeachment of witnesses and the admissibility of extrinsic evidence.

### Step 2 — Rule
The controlling legal rule is the rule against impeachment on collateral issues. This rule states that a witness cannot be impeached by evidence of prior inconsistent statements or conduct on matters that are not directly relevant to the issues in the current trial. Additionally, the rule of extrinsic evidence requires that any impeachment evidence must be established by clear and convincing evidence.

### Step 3 — Application
1. **Impeachment on a Collateral Issue**: The false testimony in the divorce proceedings is not directly relevant to the issues in the current breach of contract case. Therefore, it is a collateral issue.
2. **Extrinsic Evidence**: The defendant seeks to introduce extrinsic evidence (evidence outside the witness's own testimony) to show the false testimony. This extrinsic evidence must be established by clear and convincing evidence.
3. **Clear and Convincing Evidence**: The question does not specify whether the false testimony is established by clear and convincing evidence.

### Step 4 — Conclusion
The correct option follows from the element-by-element analysis because the false testimony in the divorce proceedings is a collateral issue and cannot be used to impeach the expert witness. The rule against impeachment on collateral issues applies here. Therefore, the evidence should be excluded.

- **Option A**: Incorrect because the evidence should not be admitted at all, regardless of how it is elicited.
- **Option B**: Incorrect because the evidence is inadmissible due to the collateral issue rule, not because it lacks clear and convincing extrinsic evidence.
- **Option C**: Correct because the evidence is impeachment on a collateral issue and should be excluded.
- **Option D**: Incorrect because the evidence is not character evidence but rather evidence of prior inconsistent statements.

Final Answer Option: C
```
