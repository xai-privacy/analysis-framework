# Question Evidence_069

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
In a tort action, a witness testified against the defendant. The defendant then called a friend to the stand, who testified that the witness had a bad reputation for veracity. The defendant then also called a second friend to testify that the witness once perpetrated a hoax on the police. The second friend's testimony is

Options:
A. admissible, provided that the hoax involves untruthfulness.
B. admissible, provided that the hoax resulted in conviction of the witness.
C. inadmissible, because it is merely cumulative impeachment.
D. inadmissible, because it is extrinsic evidence of a specific instance of misconduct.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence in a tort action. The scenario: a witness testified against the defendant. Defendant then called a friend who testified that the witness had a bad reputation for veracity. Then defendant calls a second friend to testify that the witness once perpetrated a hoax on the police. The question: the second friend's testimony is... Options: A, B, C, D.

We need to analyze under the Federal Rules of Evidence (since MBE uses FRE). The issue is impeachment of a witness by character evidence. Generally, a witness's credibility may be attacked by evidence of character for untruthfulness. There are three methods: reputation, opinion, and specific instances of conduct. However, specific instances of conduct are generally not provable by extrinsic evidence; they may be inquired into on cross-examination of the witness. But here, the second friend is testifying about a specific instance (hoax) as extrinsic evidence. Under FRE 608(b), specific instances of conduct of a witness for the purpose of attacking or supporting the witness's character for truthfulness may not be proved by extrinsic evidence. They may, however, be inquired into on cross-examination of the witness (if probative of truthfulness or untruthfulness). So extrinsic evidence of a specific instance is generally inadmissible. There is an exception for criminal convictions under FRE 609, but that requires a conviction. Here, the hoax might not have resulted in a conviction. Option B says "provided that the hoax resulted in conviction of the witness." That would make it admissible under FRE 609 if it's a crime of dishonesty or false statement, or if it's a felony and the probative value outweighs prejudice, etc. But the question says "perpetrated a hoax on the police" - that might be a crime like false report, but it's not necessarily a conviction. Option A says "provided that the hoax involves untruthfulness." That is the standard for specific instances on cross-examination under 608(b), but not for extrinsic evidence. So extrinsic evidence is generally not allowed even if it involves untruthfulness. Option C says "inadmissible because it is merely cumulative impeachment." That might be a reason to exclude if it's repetitive, but the primary rule is about extrinsic evidence. Option D says "inadmissible because it is extrinsic evidence of a specific instance of misconduct." That seems correct under FRE 608(b). However, note that there is an exception for prior convictions under 609, but that requires a conviction. The hoax might be a crime, but it's not stated that there was a conviction. So D is likely correct. Also, the first friend already gave reputation evidence. The second friend is giving specific instance evidence. Under FRE 608, reputation and opinion are allowed, but specific instances are only allowed on cross-examination. So extrinsic evidence of a specific instance is inadmissible. Therefore, answer D.

But let's double-check: Could it be admissible as a prior bad act that is not for impeachment but for some other purpose? The question says "the defendant then also called a second friend to testify that the witness once perpetrated a hoax on the police." This is clearly to impeach the witness's credibility. So it's impeachment by specific instance. Under FRE 608(b), extrinsic evidence is not admissible. So D is correct. Option B is wrong because even if it resulted in conviction, it would be admissible under 609, but that requires a conviction, and the option says "provided that the hoax resulted in conviction" - but the question doesn't state that it did. So we must assume the facts as given: the hoax was perpetrated, but no mention of conviction. So B is not necessarily correct. Option A is wrong because even if it involves untruthfulness, extrinsic evidence is still not allowed. Option C is wrong because cumulative is not the main reason; it's about extrinsic evidence. So answer D.

Thus, final answer: D.</think>The second friend's testimony is extrinsic evidence of a specific instance of misconduct offered to impeach the witness's character for truthfulness. Under Federal Rule of Evidence 608(b), such evidence is generally inadmissible; specific instances of conduct may only be inquired into on cross-examination of the witness, not proved by extrinsic evidence. The fact that the hoax involves untruthfulness (Option A) does not permit extrinsic evidence, and a conviction (Option B) is not indicated in the facts. The testimony is not merely cumulative (Option C); the primary bar is the prohibition on extrinsic evidence.

Final Answer Option: D
```
