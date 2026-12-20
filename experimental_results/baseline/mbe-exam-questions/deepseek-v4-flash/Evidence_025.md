# Question Evidence_025

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A bus passenger sued the transit company for injuries to his back from an accident caused by the company's negligence. The company denies that the passenger received any injury in accident. The passenger's counsel seeks to introduce an affidavit he obtained in preparation for trial from a physician, who has since died. The affidavit avers that the physician examined the passenger two days after the company's accident and found him suffering from a recently incurred back injury. The judge should rule the affidavit

Options:
A. admissible as a statement of present bodily condition made to a physician.
B. admissible as prior recorded testimony.
C. inadmissible, because it is irrelevant.
D. inadmissible, because it is hearsay, not within any exception.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given: "A bus passenger sued the transit company for injuries to his back from an accident caused by the company's negligence. The company denies that the passenger received any injury in accident. The passenger's counsel seeks to introduce an affidavit he obtained in preparation for trial from a physician, who has since died. The affidavit avers that the physician examined the passenger two days after the company's accident and found him suffering from a recently incurred back injury. The judge should rule the affidavit"

Options:
A. admissible as a statement of present bodily condition made to a physician.
B. admissible as prior recorded testimony.
C. inadmissible, because it is irrelevant.
D. inadmissible, because it is hearsay, not within any exception.

We need to analyze under evidence law, specifically hearsay and exceptions. The affidavit is a written statement by a physician, who is now deceased. The statement is about what the physician observed during an examination: that the passenger had a recently incurred back injury. This is a statement by the physician, offered to prove the truth of the matter asserted (that the passenger had a back injury from the accident). So it is hearsay. Is there an exception? Option A says "admissible as a statement of present bodily condition made to a physician." That exception typically applies to statements made by a patient to a physician for purposes of medical diagnosis or treatment, regarding present symptoms, etc. But here, the statement is not by the patient; it is by the physician. The physician's affidavit is the physician's own statement about his findings. That is not a statement of present bodily condition made to a physician; it is a statement by the physician. So A is incorrect.

Option B: "admissible as prior recorded testimony." Prior recorded testimony exception (FRE 804(b)(1)) requires that the testimony was given at a prior hearing or deposition, and the party against whom it is offered had an opportunity to cross-examine. Here, the affidavit was obtained in preparation for trial, not in a prior proceeding. It is not testimony under oath in a formal setting with cross-examination. So B is incorrect.

Option C: "inadmissible, because it is irrelevant." The affidavit is relevant to prove injury, so it is not irrelevant. The company denies injury, so evidence of injury is relevant. So C is incorrect.

Option D: "inadmissible, because it is hearsay, not within any exception." The affidavit is hearsay. Is there any exception that might apply? Possibly the business records exception? But it's an affidavit prepared for litigation, so likely not. Also, the physician is deceased, so maybe the "former testimony" exception? But that requires prior testimony. There is also the "statement under belief of impending death" but that's for dying declarations. Not applicable. There is "statement against interest"? The physician's statement is not against his interest. There is "excited utterance"? No. There is "present sense impression"? No. So likely no exception applies. The affidavit is hearsay and not within any exception. So D is correct.

But we should consider if there is any other exception like "recorded recollection" (FRE 803(5))? That requires the witness to have made a record of a matter about which they once had knowledge but now have insufficient recollection. Here the physician is dead, so he cannot testify. But recorded recollection is a hearsay exception that allows a writing to be read into evidence if the witness testifies that it was accurate when made. Since the physician is dead, he cannot testify. So that exception typically requires the witness to be available to testify about the record. There is also "learned treatises"? No. So D is correct.

Thus answer is D.</think>The affidavit is a written statement by a physician, offered to prove the truth of its content—that the passenger suffered a back injury from the accident. This constitutes hearsay. None of the proffered exceptions apply: Option A is incorrect because the statement is by the physician, not a patient describing present bodily condition. Option B is incorrect because the affidavit was not given in a prior proceeding with cross-examination. Option C is incorrect because the evidence is relevant to the disputed injury. Therefore, the affidavit is inadmissible hearsay without an applicable exception.

Final Answer Option: D
```
