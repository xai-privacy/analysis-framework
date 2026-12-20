# Question Evidence_071

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
In a civil suit by the plaintiff against the defendant, the defendant called a chemist as an expert witness and asked him a number of questions about his education and experience in chemistry. Over the plaintiff's objection that the witness was not shown to be qualified in chemistry, the trial court permitted the witness to testify as to his opinion in response to a hypothetical question. On cross-examination, the plaintiff asked the witness if he had failed two chemistry courses while doing his graduate work. The answer should be

Options:
A. admitted, because it is relevant to the weight to be given to the witness' testimony.
B. admitted, because specific acts bearing on truthfulness may be inquired about on cross-examination.
C. excluded, because the court has determined that the witness is qualified to testify as an expert.
D. excluded, because the witness's character has not been put in issue.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We need to analyze a civil suit where a defendant calls a chemist as an expert witness. The trial court allowed the witness to testify as an expert over plaintiff's objection that he wasn't qualified. On cross-examination, plaintiff asks if he failed two chemistry courses in graduate school. The question is whether that answer should be admitted or excluded. Options: A says admitted because relevant to weight; B says admitted because specific acts bearing on truthfulness may be inquired about on cross-examination; C says excluded because court determined witness qualified; D says excluded because witness's character not put in issue.

We need to apply evidence law, likely Federal Rules of Evidence or general principles. Expert witnesses: Under FRE 702, a witness qualified as an expert by knowledge, skill, experience, training, or education may testify. The court determines qualification. Once qualified, cross-examination may attack credibility. FRE 611(b) allows cross-examination on any matter relevant to credibility. Specific instances of conduct that are probative of truthfulness or untruthfulness may be inquired into on cross-examination under FRE 608(b), but only if they are probative of character for truthfulness or untruthfulness. However, FRE 608(b) says that specific instances of conduct of a witness, for the purpose of attacking or supporting the witness's character for truthfulness, other than conviction of crime, may not be proved by extrinsic evidence. They may, however, be inquired into on cross-examination if the court in its discretion allows. But the conduct must be probative of truthfulness. Failing a chemistry course is not typically probative of truthfulness; it's about competence or knowledge. So it's more about the witness's qualifications or the weight of his testimony. Option A says it's relevant to weight. That seems plausible: failing courses could affect his expertise, thus the weight of his opinion. But the court already determined he is qualified. However, cross-examination can still explore weaknesses in his background that affect the weight. Option B says specific acts bearing on truthfulness - but failing a course is not about truthfulness. Option C says excluded because court determined qualified - but that doesn't preclude attacking weight. Option D says excluded because character not in issue - but character for truthfulness is always in issue when a witness testifies. However, specific acts not involving truthfulness are not admissible to attack character. So the key: Is failing a course a specific act that bears on truthfulness? No. It bears on competence. So it might be admissible to show lack of knowledge or to impeach his expertise, but not as a character attack. Under FRE 608(b), it's not about truthfulness. Under FRE 611, cross-examination should be permitted on matters relevant to the case, including the witness's qualifications. Since the court already allowed him as an expert, the plaintiff can still cross-examine on his qualifications to show that his opinion should be given less weight. So the answer is likely A: admitted because relevant to weight. But we need to check if there's any rule that would exclude it. The objection was that the witness was not shown to be qualified, but the court overruled. Now on cross, plaintiff can explore that. The question is whether the specific fact of failing two courses is admissible. It is relevant to his expertise. It is not extrinsic evidence; it's cross-examination. So it should be allowed. Option C says excluded because court determined qualified - but that determination doesn't bar cross-examination on qualifications. The court's determination is preliminary; the jury still weighs credibility. So C is wrong. Option D says excluded because character not in issue - but character for truthfulness is always in issue when a witness testifies, but this is not about truthfulness. So D is not correct. Option B is wrong because it's not about truthfulness. So A is best.

Thus answer: A.</think>The question involves the admissibility of cross-examination about an expert witness's academic failures. The trial court has already determined the witness is qualified to testify as an expert, but that does not preclude the opposing party from challenging the weight of the testimony. Failing chemistry courses is relevant to the witness's expertise and the credibility of his opinion, as it may affect the weight the jury gives to his testimony. This is not a specific act bearing on truthfulness under Federal Rule of Evidence 608(b), which governs character for truthfulness, but rather a matter of competence and reliability. Therefore, the answer should be admitted because it is relevant to the weight of the testimony.

Final Answer Option: A
```
