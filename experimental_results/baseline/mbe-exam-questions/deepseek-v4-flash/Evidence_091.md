# Question Evidence_091

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A defendant is on trial for the brutal murder of a victim. The defendant's first witness testified that, in her opinion, the defendant is a peaceful and nonviolent person. The prosecution does not cross-examine the witness, who is then excused from further attendance. Which one of the following is INADMISSIBLE during the prosecution's rebuttal?

Options:
A. Testimony by the witness's former employer that the witness submitted a series of false expense vouchers two years ago.
B. Testimony by a police officer that the defendant has a long-standing reputation in the community as having a violent temper.
C. Testimony by a neighbor that the witness has a long-standing reputation in the community as an untruthful person.
D. Testimony by the defendant's former cell mate that he overheard the witness offer to provide favorable testimony if the defendant would pay her $5,000.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are asked: "Which one of the following is INADMISSIBLE during the prosecution's rebuttal?" So we need to identify the option that is not admissible as rebuttal evidence. The context: defendant's first witness testified that in her opinion, the defendant is a peaceful and nonviolent person. That is character evidence in the form of opinion testimony about a pertinent trait (peacefulness) offered by the defendant. Under FRE 404(a)(2)(A), a defendant may offer evidence of a pertinent character trait, and then the prosecution may rebut. The prosecution's rebuttal can include evidence of the defendant's bad character for the same trait (violent temper) under 404(a)(2)(A). Also, under 405, methods of proving character: on direct examination, character may be proved by testimony as to reputation or by testimony in the form of an opinion. On cross-examination, inquiry into relevant specific instances of conduct is allowed. But here, the prosecution is offering rebuttal evidence. The prosecution can call its own character witnesses to testify as to the defendant's bad character for violence, either by reputation or opinion. So option B: "Testimony by a police officer that the defendant has a long-standing reputation in the community as having a violent temper." That is admissible as rebuttal character evidence. So B is admissible.

Now, what about the other options? They involve attacking the credibility of the defendant's character witness. The prosecution may also impeach the character witness. The witness gave an opinion that defendant is peaceful. The prosecution can attack the witness's credibility. Options A, C, and D are all about impeaching the witness. But we need to determine which is inadmissible. Let's analyze each.

Option A: Testimony by the witness's former employer that the witness submitted a series of false expense vouchers two years ago. This is evidence of specific instances of conduct (dishonesty) to impeach the witness's character for truthfulness. Under FRE 608(b), specific instances of conduct of a witness for the purpose of attacking or supporting the witness's character for truthfulness may not be proved by extrinsic evidence. They may be inquired into on cross-examination of the witness (if probative of truthfulness or untruthfulness). But here, the prosecution is trying to introduce extrinsic evidence (testimony from another witness) to prove that the character witness submitted false vouchers. That is generally not allowed. However, there is an exception: if the specific instance of conduct resulted in a criminal conviction, then it may be admissible under 609. But here, it's just "submitted a series of false expense vouchers" - that sounds like fraud or dishonesty, but it's not stated that it resulted in a conviction. So it's likely a prior bad act not resulting in conviction. Under 608(b), extrinsic evidence is not admissible to prove specific instances of conduct for impeachment. So this would be inadmissible if offered to impeach the witness's character for truthfulness. But is there any other basis? Possibly it could be used to show bias? No, it's just about dishonesty. So A is likely inadmissible.

Option C: Testimony by a neighbor that the witness has a long-standing reputation in the community as an untruthful person. This is reputation evidence about the witness's character for truthfulness. Under FRE 608(a), a witness's credibility may be attacked or supported by testimony about the witness's reputation for having a character for truthfulness or untruthfulness. So that is admissible. The neighbor can testify as to the witness's reputation for untruthfulness. So C is admissible.

Option D: Testimony by the defendant's former cell mate that he overheard the witness offer to provide favorable testimony if the defendant would pay her $5,000. This is evidence of bias or interest. The witness offered to testify for payment. That is a specific instance showing bias. Bias is always relevant to impeachment, and extrinsic evidence is admissible to prove bias. Under FRE 607, any party may attack a witness's credibility. Bias is not subject to the limitations of 608; extrinsic evidence of bias is generally admissible. So D is admissible as evidence of bias (the witness had a financial interest). So D is admissible.

Thus, the only one that is likely inadmissible is A, because it is extrinsic evidence of specific instances of conduct to impeach character for truthfulness, without a conviction. But we must consider if there is any other nuance. The question says "during the prosecution's rebuttal." The prosecution is rebutting the defendant's character witness. The prosecution can also attack the witness's credibility. Option A is extrinsic evidence of a prior bad act (false expense vouchers) that is not a conviction. Under FRE 608(b), such evidence is not admissible by extrinsic evidence. So it is inadmissible. Option B is admissible as rebuttal character evidence about the defendant. Option C is admissible as reputation evidence about the witness's character for truthfulness. Option D is admissible as evidence of bias. So the answer is A.

But wait: Could option A be admissible under some other theory? For example, if the false expense vouchers are considered a crime of dishonesty, but without a conviction, it's not admissible under 609. Under 608(b), it can only be asked on cross-examination, not proved by extrinsic evidence. So it's inadmissible. So A is the correct answer.

Thus, final answer: A.</think>The prosecution's rebuttal may include evidence attacking the defendant's character witness's credibility or offering contrary character evidence about the defendant. Option A is inadmissible because it presents extrinsic evidence of specific instances of conduct (false expense vouchers) to impeach the witness's character for truthfulness, which is prohibited under Federal Rule of Evidence 608(b) unless the conduct resulted in a criminal conviction. Options B, C, and D are admissible: B as rebuttal character evidence about the defendant's violent reputation, C as reputation evidence about the witness's untruthfulness, and D as evidence of bias.

Final Answer Option: A
```
