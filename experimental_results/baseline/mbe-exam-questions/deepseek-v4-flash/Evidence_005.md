# Question Evidence_005

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
The plaintiff sues a bar for injuries suffered in an automobile accident caused by a patron of the bar. The plaintiff claims that the patron was permitted to drink too much liquor at the bar before the accident. The bar called the patron to testify and expected him to say that he was sober when he left the bar; however, on direct examination the patron testified that he may have had a little too much to drink at the bar. The bar now seeks to confront the patron with his statement made on deposition that he was sober when he left the bar. Which of the following is true concerning this statement?

Options:
A. It may be used only to refresh the patron's recollection.
B. It is admissible for impeachment and as substantive evidence that the patron was sober.
C. It is inadmissible, because the bar cannot impeach its own witness.
D. It is inadmissible, because it is hearsay not within any exception.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a legal reasoning question about evidence, specifically about impeaching a witness with a prior inconsistent statement. The scenario: Plaintiff sues a bar for injuries from an auto accident caused by a patron. Bar claims patron was sober when leaving. Bar calls patron as witness, but patron testifies on direct that he may have had too much to drink. Bar wants to confront patron with his deposition statement that he was sober. Question: Which is true concerning this statement?

Options:
A. It may be used only to refresh the patron's recollection.
B. It is admissible for impeachment and as substantive evidence that the patron was sober.
C. It is inadmissible, because the bar cannot impeach its own witness.
D. It is inadmissible, because it is hearsay not within any exception.

We need to apply Federal Rules of Evidence (or common law, but MBE typically follows FRE). Under FRE, a party may impeach its own witness. The old rule against impeaching your own witness has been abolished. So C is likely false. Also, prior inconsistent statements are admissible for impeachment. But are they admissible as substantive evidence? Under FRE 801(d)(1)(A), a prior inconsistent statement given under oath at a deposition is not hearsay and is admissible as substantive evidence if the declarant testifies and is subject to cross-examination. Here, the patron is testifying, and the deposition statement was under oath. So it qualifies as non-hearsay and can be used both for impeachment and as substantive evidence. So B seems correct. Option A says only to refresh recollection, but that's not correct because it's a prior inconsistent statement, not just a memory aid. Option D says hearsay not within exception, but it's not hearsay under FRE 801(d)(1)(A). So B is correct.

Thus answer is B.</think>The correct answer is B. Under the Federal Rules of Evidence, a party may impeach its own witness, and a prior inconsistent statement made under oath at a deposition is admissible both for impeachment and as substantive evidence if the declarant testifies and is subject to cross-examination. Here, the patron's deposition statement qualifies under FRE 801(d)(1)(A) as non-hearsay, making it admissible for both purposes.

Final Answer Option: B
```
