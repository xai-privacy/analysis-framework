# Question Evidence_212

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A defendant was charged with the crime of defrauding the federal agency where he worked as an accountant. At trial, the court allowed the defendant to call his supervisor at the large corporation where he had previously worked, who testified about the defendant's good reputation in the community for honesty. Over objection, the defendant then sought to elicit testimony from his former supervisor that on several occasions the corporation had, without incident, entrusted him with large sums of money. Should the testimony be admitted?

Options:
A. No, because the testimony is extrinsic evidence on a collateral matter.
B. No, because good character cannot be proved by specific instances of conduct unless character is an essential element of the charge or defense.
C. Yes, because it is evidence of a pertinent character trait offered by an accused.
D. Yes, because it is relevant to whether the defendant was likely to have taken money as charged in this case.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence law, specifically character evidence. The defendant is charged with defrauding the federal agency where he worked as an accountant. He called his former supervisor to testify about his good reputation for honesty. Then he seeks to elicit testimony that on several occasions the corporation entrusted him with large sums of money without incident. This is a specific instance of conduct (prior acts of trustworthiness). The question is whether this testimony should be admitted.

We need to analyze under the Federal Rules of Evidence (since it's a Multistate Bar Exam question, likely follows FRE). Character evidence rules: In a criminal case, the accused may offer evidence of a pertinent character trait. Usually, that evidence can be in the form of reputation or opinion testimony, but not specific instances of conduct, except when character is an essential element of a charge or defense. FRE 404(a)(2)(A) allows the accused to offer evidence of a pertinent character trait. But the method of proving character is governed by FRE 405. Under FRE 405(a), when character evidence is admissible under 404, proof may be made by testimony as to reputation or by testimony in the form of an opinion. On cross-examination, inquiry into specific instances of conduct is allowed. But under 405(b), when character or a trait of character is an essential element of a charge, claim, or defense, proof may also be made of specific instances of the person's conduct. So generally, specific instances are not allowed to prove character in support of a defense unless character is an essential element. Here, the defendant is trying to prove his good character for honesty through specific instances (being entrusted with money). This is not a case where character is an essential element (like defamation, negligent entrustment, etc.). So the general rule is that specific instances are not admissible to prove character when offered by the accused. The accused can only use reputation or opinion. Therefore, the testimony should not be admitted. Option B says: "No, because good character cannot be proved by specific instances of conduct unless character is an essential element of the charge or defense." That seems correct. Option A says "extrinsic evidence on a collateral matter" - that might be a different rule, but here it's about character evidence. Option C says "Yes, because it is evidence of a pertinent character trait offered by an accused." But that is too broad; the method is limited. Option D says "Yes, because it is relevant" but relevance is not enough; there are exclusionary rules. So B is correct.

Thus answer is B.</think>The defendant seeks to introduce specific instances of conduct (being entrusted with large sums of money) to prove his good character for honesty. Under the Federal Rules of Evidence, when an accused offers evidence of a pertinent character trait, proof may only be made by reputation or opinion testimony, not by specific instances of conduct, unless character is an essential element of the charge or defense. Here, character is not an essential element; it is merely circumstantial evidence of innocence. Therefore, the testimony is inadmissible.

Final Answer Option: B
```
