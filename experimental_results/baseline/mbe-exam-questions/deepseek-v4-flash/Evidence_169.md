# Question Evidence_169

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A plaintiff is suing a defendant for injuries suffered in an automobile collision. At trial the plaintiff's first witness testified that, although she did not see the accident, she heard her friend say just before the crash, "Look at the crazy way old [defendant] is driving!" The defendant offers evidence to impeach the witness's friend by asking the witness, "Isn't it true that [the friend] beat up [the defendant] just the day before the collision?" The question is

Options:
A. proper, because it tends to show possible bias of the witness's friend against the defendant.
B. proper, because it tends to show the witness's friend's character.
C. improper, because the witness's friend has no opportunity to explain or deny it.
D. improper, because impeachment cannot properly be by specific instances.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence law, specifically impeachment of a hearsay declarant. The plaintiff's first witness testified that she heard her friend say, "Look at the crazy way old [defendant] is driving!" This is hearsay if offered for the truth of the matter (that defendant was driving crazily). But the question is about impeaching the witness's friend. The defendant asks the witness (the plaintiff's first witness) "Isn't it true that [the friend] beat up [the defendant] just the day before the collision?" This is an attempt to impeach the friend's credibility. The friend is a hearsay declarant. Under the Federal Rules of Evidence, when hearsay is admitted, the declarant's credibility may be attacked as if the declarant had testified. See FRE 806. So the friend can be impeached by evidence of bias, character, etc. The question is whether this specific question is proper. The options: A says proper because it shows bias; B says proper because it shows character; C says improper because the friend has no opportunity to explain or deny; D says improper because impeachment cannot be by specific instances.

We need to determine which is correct. Under FRE 608, specific instances of conduct for impeachment of character for truthfulness are generally not allowed by extrinsic evidence, but on cross-examination, a witness may be asked about specific instances that are probative of truthfulness or untruthfulness. However, here the question is about a prior act (beating up the defendant) which is not necessarily about truthfulness; it's about bias. Bias is always relevant and can be shown by specific instances. So the question is proper to show bias. Option A says it tends to show possible bias of the witness's friend against the defendant. That seems correct. Option B says it tends to show the witness's friend's character. Character for what? Violence? That is not generally admissible to impeach credibility unless it is for truthfulness. So B is likely incorrect. Option C says improper because the friend has no opportunity to explain or deny. But under FRE 806, the declarant is treated as a witness, and the same rules apply. However, when impeaching a hearsay declarant, the party may call the declarant to explain or deny, but the question itself is not improper just because the declarant is not present. The rule allows impeachment. So C is not correct. Option D says improper because impeachment cannot be by specific instances. That is false; specific instances can be used to show bias. So D is incorrect.

Thus, the best answer is A. But we need to consider if there is any nuance: The question is asked of the plaintiff's witness, not the friend. The witness is being asked about the friend's act. That is extrinsic evidence? Actually, it's a question on cross-examination. The witness may answer yes or no. If the witness denies, the defendant may not be able to prove it by extrinsic evidence unless it's for bias? Under FRE 608(b), specific instances of conduct for attacking character for truthfulness cannot be proved by extrinsic evidence. But bias is different; extrinsic evidence is allowed. However, here the question is being asked of a witness who is not the declarant. The witness is the one who heard the statement. The defendant is asking this witness about the friend's prior act. That is essentially asking the witness to testify about the friend's bias. That is permissible if the witness has personal knowledge. The witness might know about the beating. So it's proper. The question is whether it's proper to ask that question. It is proper because it tends to show bias. So answer A.

Thus, final answer: A.</think>The question involves impeaching a hearsay declarant. Under Federal Rule of Evidence 806, the credibility of a hearsay declarant may be attacked as if the declarant had testified. Bias is a proper ground for impeachment, and specific instances of conduct may be used to show bias. Here, the question about the friend beating up the defendant the day before the collision is relevant to show possible bias against the defendant, making it proper. Option A correctly identifies this. Option B is incorrect because the question targets bias, not character for truthfulness. Option C is incorrect because the declarant's absence does not make the question improper; the party may later call the declarant to explain. Option D is incorrect because specific instances are allowed to show bias.

Final Answer Option: A
```
