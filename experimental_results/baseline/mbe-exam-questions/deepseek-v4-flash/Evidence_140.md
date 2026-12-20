# Question Evidence_140

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A defendant is charged with aggravated assault on a game warden. The defendant testified that, when he was confronted by the warden, who was armed and out of uniform, the defendant believed the warden was a robber and shot in self-defense. The state calls a witness to testify that a year earlier, he had seen the defendant shoot a man without provocation and thereafter falsely claimed self-defense. The witness's testimony is

Options:
A. admissible, as evidence of the defendant's untruthfulness.
B. admissible, as evidence that the defendant did not act in self-defense on this occasion.
C. inadmissible, because it is improper character evidence.
D. inadmissible, because it is irrelevant to the defense the defendant raised.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence admissibility in a criminal trial. The defendant is charged with aggravated assault on a game warden. The defendant claims self-defense, believing the warden was a robber. The state calls a witness to testify that a year earlier, the witness saw the defendant shoot a man without provocation and then falsely claimed self-defense. The question asks whether this testimony is admissible.

We need to analyze under the Federal Rules of Evidence (or general common law, typical for MBE). The testimony is about a prior act: the defendant shot someone and then lied about self-defense. The state wants to use it to show that the defendant is untruthful (option A) or that he did not act in self-defense on this occasion (option B). Options C and D say it's inadmissible as improper character evidence or irrelevant.

Key issues: Character evidence, prior bad acts, impeachment, and specific instances of conduct. Under FRE 404(b), evidence of other crimes, wrongs, or acts is not admissible to prove character to show action in conformity therewith, but may be admissible for other purposes, such as proof of motive, opportunity, intent, preparation, plan, knowledge, identity, absence of mistake, or lack of accident. Also, character evidence may be admissible to impeach a witness's credibility. Here, the defendant testified, so he is a witness. The prior act involves him shooting someone and then falsely claiming self-defense. That could be used to impeach his credibility as a witness (showing he has a propensity to lie about self-defense). But is it admissible as impeachment? Under FRE 608(b), specific instances of conduct of a witness for the purpose of attacking or supporting the witness's character for truthfulness may not be proved by extrinsic evidence. They may be inquired into on cross-examination if they are probative of truthfulness or untruthfulness. However, the rule prohibits extrinsic evidence of specific instances to impeach credibility. Here, the state is calling a witness to testify about the prior incident. That is extrinsic evidence. So under FRE 608(b), it would not be admissible to impeach the defendant's character for truthfulness because it's extrinsic evidence. However, there is an exception: if the prior act is a conviction, it may be admissible under FRE 609. But here it's not a conviction; it's just a prior incident. So option A (admissible as evidence of untruthfulness) is likely incorrect because extrinsic evidence is not allowed for that purpose.

Option B: admissible as evidence that the defendant did not act in self-defense on this occasion. That would be using the prior act to show that the defendant has a propensity to shoot and then claim self-defense, i.e., to show he acted in conformity with that character. That is exactly what FRE 404(b) prohibits. So it's improper character evidence. However, there might be an argument that it shows a plan or modus operandi, but the facts are not detailed enough to show a unique pattern. It's just a similar claim of self-defense. That is likely too general. So option B is probably not admissible.

Option C: inadmissible because it is improper character evidence. That seems correct under FRE 404(b). The state is trying to prove that because he did it before, he did it again. That's character evidence to show propensity, which is not allowed.

Option D: inadmissible because it is irrelevant to the defense the defendant raised. But it is relevant to the defense? The defense is self-defense. The prior act might be relevant to show that the defendant's claim of self-defense is false, but that's exactly the propensity inference. It is relevant but prejudicial. However, relevance is not the issue; it's about character evidence. So D says it's irrelevant, but it is relevant (it has some probative value), but it's inadmissible for other reasons. So D is not the best answer.

Thus, the correct answer is likely C: inadmissible because it is improper character evidence. But we need to consider if there is any other basis. Also, note that the defendant testified, so his credibility is at issue. But as noted, extrinsic evidence of specific instances is not allowed to impeach. So the testimony is not admissible for impeachment either. So C is correct.

However, there is a nuance: Under FRE 404(a)(2), in a criminal case, the defendant may introduce evidence of his own character, and then the prosecution may rebut. But here the defendant hasn't introduced character evidence; he just testified. So that's not applicable. Also, under 404(b), evidence of other acts may be admissible for non-character purposes, such as to show intent, knowledge, or absence of mistake. Here, the defendant's state of mind (belief that warden was robber) is at issue. The prior act might show that he has a pattern of claiming self-defense falsely, which could be used to show that his current claim is also false. But that is still a propensity inference. Courts often allow evidence of prior false claims of self-defense to show modus operandi or plan? Possibly, but it's a stretch. Typically, prior acts are admissible if they are relevant to a non-character issue, such as intent. But here, the defendant's intent is that he believed he was in danger. The prior act shows he previously lied about self-defense, which might suggest he is lying now. That is essentially character for untruthfulness or propensity to use self-defense as a pretext. That is exactly the kind of propensity evidence that 404(b) prohibits. So it's not admissible for that purpose. Therefore, C is correct.

Thus, final answer: C.</think>The testimony about the defendant's prior act of shooting a man and falsely claiming self-defense is inadmissible because it is improper character evidence. Under Federal Rule of Evidence 404(b), evidence of other crimes or acts is not admissible to prove a person's character in order to show that on a particular occasion the person acted in accordance with that character. Here, the state seeks to use the prior incident to suggest that the defendant acted in conformity with a propensity to shoot and then falsely claim self-defense, which is precisely the prohibited inference. While the defendant testified, making his credibility relevant, extrinsic evidence of specific instances of conduct to impeach truthfulness is not permitted under FRE 608(b); such impeachment is limited to cross-examination. The testimony is not admissible for any other non-character purpose, as it does not demonstrate a unique modus operandi or directly rebut a specific element of the defense beyond propensity. Therefore, the evidence is inadmissible.

Final Answer Option: C
```
