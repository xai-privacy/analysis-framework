# Question Evidence_035

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A plaintiff sued a defendant for injuries the plaintiff received in an automobile accident. The plaintiff claims the defendant was negligent in (a) exceeding the posted speed limit of 35 m.p.h., (b) failing to keep a lookout, and (c) crossing the center line. A bystander, the plaintiff's eyewitness, testified on cross-examination that the defendant was wearing a green sweater at the time of the accident. The defendant's counsel calls another witness to testify that the defendant's sweater was blue. The defendant's witness' testimony is

Options:
A. admissible as substantive evidence of a material fact.
B. admissible as bearing on the bystander's truthfulness and veracity.
C. inadmissible, because it has no bearing on the capacity of the bystander to observe.
D. inadmissible, because it is extrinsic evidence of a collateral matter.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given: "A plaintiff sued a defendant for injuries the plaintiff received in an automobile accident. The plaintiff claims the defendant was negligent in (a) exceeding the posted speed limit of 35 m.p.h., (b) failing to keep a lookout, and (c) crossing the center line. A bystander, the plaintiff's eyewitness, testified on cross-examination that the defendant was wearing a green sweater at the time of the accident. The defendant's counsel calls another witness to testify that the defendant's sweater was blue. The defendant's witness' testimony is"

Options:
A. admissible as substantive evidence of a material fact.
B. admissible as bearing on the bystander's truthfulness and veracity.
C. inadmissible, because it has no bearing on the capacity of the bystander to observe.
D. inadmissible, because it is extrinsic evidence of a collateral matter.

We need to determine which is correct. This is a evidence law question, likely about impeachment by contradiction or extrinsic evidence of collateral matters. The bystander testified on cross-examination that the defendant was wearing a green sweater. The defendant wants to call another witness to say the sweater was blue. This is a contradiction about a detail that is not directly relevant to the negligence claims (speeding, lookout, crossing center line). The color of the sweater is not a material fact in the case. So it is a collateral matter. Under evidence rules, you cannot impeach a witness on a collateral matter by extrinsic evidence; you are stuck with the witness's answer on cross-examination. However, there is an exception: if the matter is relevant to the witness's bias, interest, or capacity to observe, etc. But here, the color of the sweater does not bear on the bystander's capacity to observe (like eyesight) or truthfulness? Actually, it might bear on truthfulness if the witness is lying about the color, but the general rule is that you cannot contradict a witness on a collateral matter with extrinsic evidence. The purpose of the testimony is to show that the bystander was mistaken or lying about the color, but that is impeachment by contradiction. However, the rule is that if the matter is collateral, extrinsic evidence is not allowed. The matter is collateral if it is not relevant to the issues in the case. Here, the color of the sweater is not relevant to negligence. So it is collateral. Therefore, the testimony is inadmissible. Option D says "inadmissible, because it is extrinsic evidence of a collateral matter." That seems correct. Option C says "inadmissible, because it has no bearing on the capacity of the bystander to observe." That is also a reason, but it is more specific: capacity to observe is one aspect, but the general rule is collateral matter. Option C is not entirely accurate because it might also bear on truthfulness, but the rule is about collateral matters. Option B says admissible as bearing on truthfulness and veracity. But that is not allowed if it's collateral. Option A says admissible as substantive evidence of a material fact, but it's not material. So D is the best answer.

Thus, final answer: D.</think>The defendant's witness testimony about the color of the sweater is extrinsic evidence offered to contradict the bystander's statement on a matter that is not relevant to the negligence claims (speeding, lookout, crossing center line). Under evidence rules, a witness cannot be impeached on a collateral matter by extrinsic evidence; the cross-examiner is bound by the witness's answer. The color of the sweater has no bearing on the material facts of the case, so the testimony is inadmissible.

Final Answer Option: D
```
