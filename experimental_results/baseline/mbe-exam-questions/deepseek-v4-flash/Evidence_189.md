# Question Evidence_189

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
The defendant, a young doctor, is charged with falsely claiming deductions on her federal income tax return. At trial, a witness testified for the defendant that she has a reputation in the community for complete honesty. After a sidebar conference at which the prosecutor gave the judge a record showing that the defendant's medical school had disciplined her for altering her transcript, the prosecutor proposes to ask the witness on cross-examination: "Have you ever heard that the defendant falsified her medical school transcript?" Is the prosecutor's question proper?

Options:
A. No, because it calls for hearsay not within any exception.
B. No, because its minimal relevance on the issue of income tax fraud is substantially outweighed by the danger of unfair prejudice.
C. Yes, because an affirmative answer will be probative of the defendant's bad character for honesty and, therefore, her guilt.
D. Yes, because an affirmative answer will impeach the witness's credibility.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence law, specifically about character evidence and impeachment. The scenario: Defendant is charged with falsely claiming deductions on her federal income tax return. At trial, a witness testified for the defendant that she has a reputation in the community for complete honesty. The prosecutor proposes to ask on cross-examination: "Have you ever heard that the defendant falsified her medical school transcript?" The prosecutor has a record showing that the defendant's medical school had disciplined her for altering her transcript. The question is whether this cross-examination question is proper.

We need to analyze under the Federal Rules of Evidence (since it's a Multistate Bar Exam question, likely follows FRE). The key issues: character evidence, reputation evidence, and impeachment of character witness.

The defendant introduced evidence of her good character for honesty through a reputation witness. Under FRE 404(a)(2)(A), a defendant in a criminal case may offer evidence of a pertinent character trait, and then the prosecution may offer evidence to rebut it. Also, under FRE 405, methods of proving character: (a) by reputation or opinion, and on cross-examination, inquiry into relevant specific instances of conduct is allowed. Specifically, FRE 405(a) says: "On cross-examination of the character witness, the court may allow an inquiry into relevant specific instances of the person's conduct." Also, there is the rule about "have you heard" questions. Traditionally, when a character witness testifies to good reputation, the opposing party may ask on cross-examination about specific instances of conduct that are inconsistent with that reputation, to test the witness's knowledge and credibility. This is not hearsay because it is not offered for the truth of the matter asserted, but to impeach the witness's basis of knowledge. So the question is proper if it is in good faith and based on a reasonable belief that the incident occurred. Here, the prosecutor has a record showing discipline, so good faith is likely.

Option A: "No, because it calls for hearsay not within any exception." This is incorrect because the question is not hearsay; it is not offered for the truth, but to impeach the witness's knowledge or to test the basis of the reputation testimony. So A is wrong.

Option B: "No, because its minimal relevance on the issue of income tax fraud is substantially outweighed by the danger of unfair prejudice." This is a Rule 403 balancing. But the question is not about the defendant's guilt directly; it's about impeaching the character witness. The probative value is high for testing the witness's knowledge of the defendant's reputation. The danger of unfair prejudice might be considered, but courts generally allow such cross-examination because it is a well-established method of impeaching character witnesses. The question is proper if it is relevant to the witness's knowledge. The fact that it involves a different kind of dishonesty (transcript alteration) is still relevant to the trait of honesty. So B is likely not correct because the probative value is not minimal; it is directly relevant to the witness's claim that the defendant has a reputation for honesty. Also, the court has discretion, but the question is whether it is proper, and typically it is allowed. So B is not the best answer.

Option C: "Yes, because an affirmative answer will be probative of the defendant's bad character for honesty and, therefore, her guilt." This is problematic because character evidence is not admissible to prove conduct in conformity with character, except in limited circumstances. The prosecution cannot introduce evidence of bad character to prove guilt unless the defendant opens the door. Here, the defendant introduced good character evidence, so the prosecution may rebut with evidence of bad character. But the method is through cross-examination of the character witness, not by introducing extrinsic evidence. The question "have you ever heard" is a proper method to test the witness. However, the reason given in C is that it is probative of bad character and therefore guilt. That is not the proper purpose; the proper purpose is to impeach the witness's knowledge or to show that the reputation is not accurate. The jury may infer that the defendant has bad character, but the direct purpose is impeachment. The rule allows such questions to test the witness, not to prove the defendant's character. But the question is whether the prosecutor's question is proper. The answer "Yes" is correct, but the reason in C might be flawed because it states the purpose as proving guilt, which is not the proper evidentiary purpose. However, the question asks: "Is the prosecutor's question proper?" and then gives reasons. We need to select the best answer. Option D says: "Yes, because an affirmative answer will impeach the witness's credibility." That is the correct reason. The question is proper because it is a recognized method of impeaching a character witness by showing that the witness is not aware of contrary instances, thus undermining the basis of the reputation testimony. So D is the correct answer.

Let's double-check: Under FRE 405(a), "On cross-examination of the character witness, the court may allow an inquiry into relevant specific instances of the person's conduct." The question "Have you ever heard" is a classic form. The prosecutor has a good faith basis (the record). So it is proper. The purpose is to impeach the witness's knowledge, not to prove the defendant's character directly. So D is correct.

Thus, final answer is D.</think>The prosecutor's question is proper because it is a recognized method of impeaching a character witness who has testified to the defendant's good reputation for honesty. Under Federal Rule of Evidence 405(a), on cross-examination of a character witness, the court may allow inquiry into relevant specific instances of the person's conduct to test the witness's knowledge and the basis of the reputation testimony. The question "Have you ever heard that the defendant falsified her medical school transcript?" is not hearsay, as it is not offered for the truth of the matter but to challenge the witness's familiarity with the defendant's reputation. The prosecutor has a good faith basis (the disciplinary record), and the question is directly relevant to the witness's credibility regarding the claimed reputation for honesty. While the evidence may carry some risk of prejudice, its probative value in impeaching the witness is substantial, and such cross-examination is generally permitted. Options A and B are incorrect because the question is not hearsay and its relevance is not substantially outweighed by prejudice. Option C incorrectly states the purpose as proving guilt, whereas the proper purpose is impeachment.

Final Answer Option: D
```
