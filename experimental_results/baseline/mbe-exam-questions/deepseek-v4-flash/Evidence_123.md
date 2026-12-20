# Question Evidence_123

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
In an automobile collision case brought by a plaintiff against a defendant, the plaintiff introduced evidence that a bystander made an excited utterance that the defendant ran the red light. The defendant called a witness to testify that later the bystander, now deceased, told the witness that the defendant went through a yellow light. The witness's testimony should be

Options:
A. excluded, because it is hearsay not within any exception.
B. excluded, because the bystander is not available to explain or deny the inconsistency.
C. admitted only for the purpose of impeaching the bystander.
D. admitted as impeachment and as substantive evidence of the color of the light.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence, specifically hearsay and impeachment. The scenario: In an automobile collision case, plaintiff introduces evidence that a bystander made an excited utterance that defendant ran the red light. Then defendant calls a witness to testify that later the bystander (now deceased) told the witness that defendant went through a yellow light. The question: The witness's testimony should be... Options: A. excluded as hearsay not within any exception; B. excluded because bystander not available to explain or deny inconsistency; C. admitted only for impeachment of bystander; D. admitted as impeachment and substantive evidence.

We need to analyze under the Federal Rules of Evidence (since MBE uses FRE). The bystander's statement to the witness is hearsay if offered for the truth of the matter asserted. The bystander is deceased, so unavailable. But there might be an exception? The statement is a prior inconsistent statement? But the bystander is not a party; he is a third-party witness. The plaintiff introduced the bystander's excited utterance as substantive evidence (since excited utterance is an exception to hearsay). So the bystander's statement was admitted as substantive evidence. Now the defendant wants to introduce a later statement by the same bystander that contradicts the first statement. This later statement is also hearsay if offered for its truth. But it might be admissible as a prior inconsistent statement of a witness? However, the bystander is not a witness at trial; he is deceased. The defendant is calling a witness to testify about what the bystander said. That is hearsay. There is no hearsay exception for a prior inconsistent statement of a non-party witness unless the declarant is testifying and subject to cross-examination. Under FRE 801(d)(1)(A), a prior inconsistent statement is not hearsay if the declarant testifies and is subject to cross-examination about the prior statement. Here, the bystander is deceased, so he cannot testify. So that rule does not apply. Also, there is no other hearsay exception that would cover this statement? Possibly a statement against interest? But it's not necessarily against interest; it's just a different statement. Or maybe as a residual exception? Unlikely. So the statement is hearsay and not within any exception. But option C says admitted only for impeachment of the bystander. However, impeachment of a witness who is not testifying? Typically, you can impeach a hearsay declarant if their statement has been admitted. Under FRE 806, when a hearsay statement is admitted, the credibility of the declarant may be attacked, and if attacked, the party may introduce evidence of any inconsistent statement by the declarant, even if the declarant is not available to explain or deny. So here, the plaintiff introduced the bystander's excited utterance as substantive evidence. That makes the bystander a hearsay declarant. Under Rule 806, the defendant may attack the declarant's credibility by introducing evidence of an inconsistent statement. That evidence is admissible for impeachment purposes, but not as substantive evidence unless it falls under an exception. So the witness's testimony about the bystander's later statement would be admissible to impeach the bystander's credibility, but not as substantive evidence of the color of the light. Option C says "admitted only for the purpose of impeaching the bystander." That seems correct. Option D says admitted as impeachment and substantive evidence, which would be wrong because it doesn't qualify as substantive evidence. Option B says excluded because bystander not available to explain or deny inconsistency. But Rule 806 specifically allows impeachment even if the declarant is unavailable. So B is incorrect. Option A says excluded as hearsay not within any exception. But it is admissible for impeachment under Rule 806, so not excluded entirely. So the correct answer is C.

Thus, final answer: C.</think>The witness's testimony about the bystander's later statement is hearsay if offered for its truth, but it is admissible for impeachment purposes under Federal Rule of Evidence 806. Since the plaintiff introduced the bystander's excited utterance as substantive evidence, the defendant may attack the declarant's credibility by introducing evidence of an inconsistent statement, even though the bystander is deceased and unavailable. The statement is not admissible as substantive evidence because it does not fall under a hearsay exception, and Rule 806 only permits its use for impeachment.

Final Answer Option: C
```
