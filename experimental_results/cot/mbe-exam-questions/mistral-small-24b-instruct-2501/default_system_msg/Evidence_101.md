# Question Evidence_101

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
At the defendant's trial for stealing an automobile, the defendant called a character witness who testified that the defendant had an excellent reputation for honesty. In rebuttal, the prosecutor calls another witness to testify that he recently saw the defendant cheat on a college examination. The prosecution witness's testimony should be

Options:
A. admitted, because the defendant has "opened the door" to the prosecutor's proof of bad character evidence.
B. admitted, because the cheating involves "dishonesty or false statement."
C. excluded, because it has no probative value on any issue in the case.
D. excluded, because the defendant's cheating can be inquired into only on cross-examination of the defendant's witness.

Provide your explanation following the exact headings above and end with:
Final Answer Option: <A, B, C, D>
[/INST]
```

## Model response

```text
### Step 1 — Issue
The precise legal question raised by the facts is whether the prosecution's witness testimony about the defendant cheating on a college examination should be admitted in rebuttal to the defendant's character witness testimony. The governing area of law is the rules of evidence, specifically those pertaining to character evidence and rebuttal evidence.

### Step 2 — Rule
The controlling legal rule is that character evidence is generally inadmissible to prove that a person acted in conformity with that character on a particular occasion. However, there are exceptions:
1. **Character Evidence by the Defendant**: A defendant may introduce evidence of their own good character.
2. **Rebuttal Evidence**: The prosecution may introduce evidence of bad character to rebut the defendant's evidence of good character, but only if it is specific to the trait of character that the defendant has put into issue.
3. **Specific Acts of Misconduct**: The prosecution can introduce specific acts of misconduct to rebut the defendant's character evidence, but these acts must be similar to the trait of character in question.

### Step 3 — Application
1. **Character Evidence by the Defendant**: The defendant introduced a character witness to testify about their excellent reputation for honesty.
2. **Rebuttal Evidence**: The prosecution's witness testimony about the defendant cheating on a college examination is intended to rebut the defendant's character evidence.
3. **Specific Acts of Misconduct**: The act of cheating on an examination involves dishonesty, which is directly related to the trait of honesty that the defendant put into issue.

### Step 4 — Conclusion
The prosecution's witness testimony about the defendant cheating on a college examination should be admitted because it is a specific act of misconduct that directly relates to the trait of honesty, which the defendant put into issue with their character witness. This testimony is admissible as rebuttal evidence to the defendant's character evidence.

Final Answer Option: A
```
