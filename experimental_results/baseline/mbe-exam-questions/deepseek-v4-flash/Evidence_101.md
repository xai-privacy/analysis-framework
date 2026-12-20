# Question Evidence_101

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
At the defendant's trial for stealing an automobile, the defendant called a character witness who testified that the defendant had an excellent reputation for honesty. In rebuttal, the prosecutor calls another witness to testify that he recently saw the defendant cheat on a college examination. The prosecution witness's testimony should be

Options:
A. admitted, because the defendant has "opened the door" to the prosecutor's proof of bad character evidence.
B. admitted, because the cheating involves "dishonesty or false statement."
C. excluded, because it has no probative value on any issue in the case.
D. excluded, because the defendant's cheating can be inquired into only on cross-examination of the defendant's witness.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence law, specifically character evidence. The defendant is on trial for stealing an automobile. The defendant calls a character witness who testifies that the defendant has an excellent reputation for honesty. In rebuttal, the prosecutor calls a witness to testify that he recently saw the defendant cheat on a college examination. The question asks whether this testimony should be admitted or excluded, and the options are based on evidentiary rules.

We need to analyze under the Federal Rules of Evidence (or common law, typical for MBE). The key issue is character evidence. Generally, character evidence is not admissible to prove that a person acted in conformity with that character on a particular occasion. However, there are exceptions. One exception is that the defendant in a criminal case may introduce evidence of a pertinent character trait. If the defendant does so, the prosecution may rebut by offering evidence of the defendant's bad character for the same trait. Here, the defendant called a character witness who testified that the defendant has an excellent reputation for honesty. Honesty is a pertinent character trait for the crime of stealing an automobile (theft involves dishonesty). So the defendant has "opened the door" to character evidence. The prosecution may then rebut by calling witnesses to testify to the defendant's bad character for honesty. However, there are limitations: the prosecution's rebuttal evidence must be in the form of reputation or opinion testimony, not specific instances of conduct, unless the specific instances are used to cross-examine the character witness. Under FRE 405, when character evidence is admissible, it may be proved by testimony as to reputation or by testimony in the form of an opinion. On cross-examination, inquiry is allowable into relevant specific instances of conduct. But the prosecution's direct examination of a rebuttal witness? The prosecution is calling a new witness to testify that he saw the defendant cheat on an exam. That is a specific instance of conduct. Is that admissible on direct examination? Generally, specific instances are not admissible to prove character; they are only allowed on cross-examination of a character witness. However, there is an exception: if the character evidence is an essential element of a charge, claim, or defense, then specific instances may be proved. But here, it's not an essential element. So the typical rule is that when the defendant introduces character evidence, the prosecution may rebut by calling witnesses to testify to the defendant's bad reputation or opinion, but not by introducing specific instances of conduct on direct examination. The prosecution may, however, cross-examine the defendant's character witness about specific instances to test the witness's knowledge. But here, the prosecutor is calling a new witness to testify directly about a specific instance. That is generally not allowed. Option D says: "excluded, because the defendant's cheating can be inquired into only on cross-examination of the defendant's witness." That seems correct. Option A says "admitted, because the defendant has 'opened the door' to the prosecutor's proof of bad character evidence." But "opening the door" allows rebuttal character evidence, but the form of that evidence is limited. Option B says "admitted, because the cheating involves 'dishonesty or false statement.'" That might refer to FRE 609 for impeachment, but here it's not impeachment; it's substantive character evidence. Also, cheating on an exam involves dishonesty, but that doesn't automatically make it admissible as character evidence. Option C says "excluded, because it has no probative value on any issue in the case." That is not accurate; it does have probative value on character, but it's excluded for policy reasons.

Thus, the correct answer is likely D. However, we must consider if there is any nuance. Under the Federal Rules, when a defendant introduces character evidence, the prosecution may rebut by calling witnesses to testify to the defendant's bad character, but the form of that testimony is limited to reputation or opinion, not specific instances. Specific instances can only be inquired into on cross-examination of the character witness. So a new witness cannot testify directly about a specific instance. Therefore, the testimony should be excluded. Option D states that the cheating can be inquired into only on cross-examination of the defendant's witness. That is correct.

Thus, answer is D.

But let's double-check: Some jurisdictions might allow specific instances if they are independently relevant, but here the only relevance is to show character. Also, note that the cheating is "recently saw" so it's a specific act. The prosecution is trying to prove bad character by specific act, which is generally not allowed. So D is correct.

Final Answer Option: D</think>The defendant introduced character evidence by calling a witness to testify about his excellent reputation for honesty, which is a pertinent trait for the crime of stealing an automobile. This "opens the door" for the prosecution to rebut with evidence of the defendant's bad character for the same trait. However, under the Federal Rules of Evidence, character evidence may be proved by reputation or opinion testimony, but not by specific instances of conduct on direct examination. Specific instances are only permissible on cross-examination of a character witness to test the witness's knowledge or basis for the opinion. Here, the prosecutor is calling a new witness to testify directly about a specific instance (cheating on an exam), which is inadmissible as substantive character evidence. Therefore, the testimony should be excluded.

Final Answer Option: D
```
