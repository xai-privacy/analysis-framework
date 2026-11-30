# Question Evidence_010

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
The precise legal question raised by the facts is whether the trial judge would rule a specific cross-examination question improper. The governing area of law is the rules of evidence, specifically those pertaining to the cross-examination of witnesses and the admissibility of evidence.

### Step 2 — Rule
The controlling legal rule is the rule against improper cross-examination. This rule includes several key principles:
1. **Relevance**: The question must be relevant to the case.
2. **Impeachment**: The question must be designed to impeach the witness's credibility.
3. **Prior Bad Acts**: Questions about prior bad acts are generally inadmissible unless they are relevant to the witness's credibility or character for truthfulness.
4. **Specificity**: The question must be specific and not overly broad or prejudicial.
5. **Time Limit**: Questions about prior convictions must be within a certain time frame, typically within the last 10 years, unless the conviction is for a crime involving dishonesty or false statement.

### Step 3 — Application
Let's map the specific facts from the question to each element of the rule:

- **Option A**: "Isn't it a fact that you are the plaintiff's close friend?"
  - **Relevance**: Relevant to the witness's bias.
  - **Impeachment**: Impeaches the witness's credibility by showing bias.
  - **Prior Bad Acts**: Not applicable.
  - **Specificity**: Specific and not overly broad.
  - **Time Limit**: Not applicable.

- **Option B**: "Isn't it true that you are known in the community as 'Lush' because of your addiction to alcohol?"
  - **Relevance**: Not directly relevant to the case.
  - **Impeachment**: Impeaches the witness's credibility by showing a character flaw.
  - **Prior Bad Acts**: Not applicable.
  - **Specificity**: Specific but prejudicial.
  - **Time Limit**: Not applicable.

- **Option C**: "Didn't you fail to report some income on your tax return last year?"
  - **Relevance**: Not directly relevant to the case.
  - **Impeachment**: Impeaches the witness's credibility by showing dishonesty.
  - **Prior Bad Acts**: Relevant to the witness's character for truthfulness.
  - **Specificity**: Specific but prejudicial.
  - **Time Limit**: Not applicable.

- **Option D**: "Weren't you convicted, seven years ago in this court, of obtaining money under false pretenses?"
  - **Relevance**: Relevant to the witness's credibility.
  - **Impeachment**: Impeaches the witness's credibility by showing a prior conviction.
  - **Prior Bad Acts**: Relevant to the witness's character for truthfulness.
  - **Specificity**: Specific and not overly broad.
  - **Time Limit**: The conviction is more than 10 years old and does not involve dishonesty or false statement.

### Step 4 — Conclusion
The correct option follows from the element-by-element analysis because Option D involves a prior conviction that is more than 10 years old and does not involve dishonesty or false statement, making it inadmissible under the rules of evidence. The other options are either relevant to the witness's credibility or character for truthfulness, or they are specific and not overly broad.

Final Answer Option: D
```
