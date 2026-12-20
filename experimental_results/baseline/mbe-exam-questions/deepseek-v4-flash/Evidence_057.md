# Question Evidence_057

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
Cars driven by the plaintiff and the defendant collided, and the defendant was charged with driving while intoxicated in connection with the accident. She pleaded guilty and was merely fined, although under the statute the court could have sentenced her to two years in prison. Thereafter, the plaintiff, alleging that the defendant's intoxication had caused the collision, sued the defendant for damages. At trial, the plaintiff offers the properly authenticated record of the defendant's conviction. The record should be

Options:
A. admitted as proof of the defendant's character.
B. admitted as proof of the defendant's intoxication.
C. excluded, because the conviction was not the result of a trial.
D. excluded, because it is hearsay, not within any exception.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a legal reasoning question about evidence. The scenario: plaintiff and defendant collided. Defendant pleaded guilty to DWI, fined. Plaintiff sues for damages, alleging intoxication caused collision. At trial, plaintiff offers record of defendant's conviction. Question: should it be admitted? Options: A. as proof of character; B. as proof of intoxication; C. excluded because not result of trial; D. excluded as hearsay not within exception.

We need to analyze under evidence rules, likely Federal Rules of Evidence or common law. This is a civil case. The conviction is for a crime (DWI). The plaintiff wants to use it to prove that defendant was intoxicated at the time of the accident. The conviction is based on a guilty plea, not a trial. Under FRE 803(22) (or 803(22) for judgments of previous convictions), there is an exception to hearsay for judgments of conviction of a crime punishable by death or imprisonment for more than one year, to prove any fact essential to the judgment. But note: the rule says "evidence of a final judgment of conviction is admissible if: (A) the judgment was entered after a trial or upon a plea of guilty (but not on a plea of nolo contendere); (B) the conviction was for a crime punishable by death or by imprisonment for more than a year; (C) the evidence is admitted to prove any fact essential to the judgment; and (D) when offered by the prosecutor in a criminal case for a purpose other than impeachment, the judgment was against the defendant." Also, there is a limitation: "The pendency of an appeal may be shown but does not affect admissibility." So here, the defendant pleaded guilty, so it's a plea of guilty, not nolo. The crime: DWI, and the statute allowed up to two years in prison, so it's punishable by imprisonment for more than one year (2 years). So it qualifies under the rule. The fact essential to the judgment: intoxication is an element of DWI. So the conviction can be used to prove that the defendant was intoxicated. However, there is also a character evidence issue? Option A says "as proof of the defendant's character." That would be impermissible character evidence under FRE 404, but the conviction is not being offered to prove character, but to prove a specific fact (intoxication). So B is correct. Option C: excluded because not result of trial? But the rule explicitly includes guilty pleas. So C is wrong. Option D: hearsay not within any exception? But it is within the exception of 803(22). So D is wrong. Thus answer is B.

But we must consider if there are any other nuances. Under common law, some jurisdictions might treat guilty pleas differently? But the MBE follows Federal Rules. Also, note that the conviction is for a crime, and in a civil case, it is admissible as an exception to hearsay. Also, it might be admissible under FRE 803(22) as a judgment of previous conviction. So B is correct.

Thus final answer: B.</think>The record of the defendant's conviction for driving while intoxicated is admissible under Federal Rule of Evidence 803(22), which provides an exception to the hearsay rule for judgments of conviction for crimes punishable by imprisonment for more than one year, when offered to prove any fact essential to the judgment. Here, the statute allowed up to two years in prison, and the defendant's guilty plea satisfies the requirement that the judgment be entered after a trial or guilty plea. Intoxication is an essential element of the DWI offense, so the conviction is relevant to prove that fact in the civil suit. The conviction is not offered to prove character, but rather a specific fact, so option A is incorrect. Option C is wrong because a guilty plea is sufficient under the rule. Option D is incorrect because the hearsay exception applies.

Final Answer Option: B
```
