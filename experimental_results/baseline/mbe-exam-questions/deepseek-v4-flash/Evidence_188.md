# Question Evidence_188

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A defendant is on trial for attempted fraud. The state charges that the defendant switched a price tag from a cloth coat to a more expensive fur-trimmed coat and then presented the latter for purchase at the cash register. The defendant testified in her own behalf that the tag must have been switched by someone else. On cross-examination, the prosecutor asks whether the defendant was convicted on two prior occasions of misdemeanor fraud in the defrauding of a retailer by the same means of switching the price tag on a fur-trimmed coat. Is the question about the convictions for the earlier crimes proper?

Options:
A. It is not proper either to impeach the defendant or to prove that the defendant committed the crime.
B. It is proper both to prove that the defendant committed the crime and to impeach the defendant.
C. It is proper to impeach the defendant, but not to prove that the defendant committed the crime.
D. It is proper to prove the defendant committed the crime, but not to impeach the defendant.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We need to analyze a question about the admissibility of prior convictions for impeachment or substantive evidence. The defendant is on trial for attempted fraud. She testified that someone else switched the tag. Prosecutor asks on cross about two prior misdemeanor fraud convictions for switching price tags on fur-trimmed coats. The question: Is the question about the convictions proper? Options: A: not proper for either impeachment or to prove crime; B: proper for both; C: proper for impeachment but not to prove crime; D: proper to prove crime but not impeachment.

We need to consider rules of evidence, specifically Federal Rules of Evidence (or common law) regarding character evidence and impeachment. Typically, prior convictions can be used to impeach a witness's credibility under certain conditions. For a defendant testifying, prior convictions may be admissible for impeachment if they are for crimes involving dishonesty or false statement, regardless of whether they are felonies or misdemeanors. Also, under FRE 609, a conviction for a crime punishable by death or imprisonment for more than one year (felony) is admissible subject to balancing, but for crimes involving dishonesty or false statement, they are admissible regardless of punishment. Here, the prior convictions are for misdemeanor fraud. Fraud typically involves dishonesty. So they are crimes of dishonesty. Therefore, they are admissible for impeachment under FRE 609(a)(2) (crimes involving dishonesty or false statement). However, there is also a rule that evidence of other crimes is not admissible to prove the defendant's character to show action in conformity therewith (FRE 404(b)). So the prior convictions cannot be used to prove that the defendant committed the current crime (substantive evidence) unless they fall under an exception (e.g., motive, intent, plan, etc.). Here, the prosecutor is asking about the prior convictions on cross-examination. The question is whether it is proper. The purpose likely is to impeach the defendant's credibility, not to prove she committed the crime. But the question might also be used to suggest propensity. However, the rules allow impeachment with prior convictions of dishonesty. So it is proper for impeachment. But is it proper to prove the crime? No, because that would be improper character evidence. So the correct answer is C: proper to impeach, but not to prove the crime.

But we need to consider if there are any limitations: The prior convictions are misdemeanors. Under FRE 609(a)(2), crimes involving dishonesty or false statement are admissible regardless of the punishment. So they are admissible for impeachment. However, there is also a rule that if more than 10 years have passed, there are restrictions, but no time frame is given. So we assume it's within 10 years. Also, the defendant is testifying, so she is a witness. So the question is proper for impeachment. But the prosecutor's question is about the convictions. The question itself is proper if it is for impeachment. However, the answer choices are about whether the question is proper for those purposes. So C seems correct.

Option A says not proper for either. That would be wrong because it is proper for impeachment. Option B says proper for both, but it's not proper to prove the crime. Option D says proper to prove the crime but not impeachment, which is opposite. So C is correct.

Thus final answer: C.</think>The question concerns the admissibility of prior convictions for impeachment or substantive evidence. Under the Federal Rules of Evidence, prior convictions for crimes involving dishonesty or false statement, such as fraud, are admissible to impeach a witness's credibility, regardless of whether the crime is a felony or misdemeanor. Here, the defendant's prior misdemeanor fraud convictions involve dishonesty, so they are proper for impeachment. However, evidence of other crimes is not admissible to prove the defendant's character or propensity to commit the charged crime (FRE 404(b)), so the convictions cannot be used as substantive evidence to prove the defendant committed the attempted fraud. Therefore, the question is proper for impeachment but not to prove the crime.

Final Answer Option: C
```
