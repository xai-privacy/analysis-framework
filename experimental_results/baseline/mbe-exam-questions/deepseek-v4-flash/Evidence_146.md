# Question Evidence_146

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A corporation sued its former vice president for return of $230,000 that had been embezzled during the previous two years. Called by the corporation as an adverse witness, the vice president testified that his annual salary had been $75,000, and he denied the embezzlement. The corporation calls a banker to show that, during the two-year period, the vice president had deposited $250,000 in his bank account. The banker's testimony is

Options:
A. admissible as circumstantial evidence of the vice president's guilt.
B. admissible to impeach the vice president.
C. inadmissible, because its prejudicial effect substantially outweighs its probative value.
D. inadmissible, because the deposits could have come from legitimate sources.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a legal reasoning question from the Multistate Bar Examination. The scenario: A corporation sues its former vice president for return of $230,000 embezzled over two years. The corporation calls the vice president as an adverse witness; he testifies his salary was $75,000 and denies embezzlement. Then the corporation calls a banker to show that during the two-year period, the vice president deposited $250,000 in his bank account. The question: The banker's testimony is... Options: A. admissible as circumstantial evidence of the vice president's guilt; B. admissible to impeach the vice president; C. inadmissible, because its prejudicial effect substantially outweighs its probative value; D. inadmissible, because the deposits could have come from legitimate sources.

We need to analyze under evidence law, likely Federal Rules of Evidence (since MBE uses FRE). The testimony is about bank deposits. The vice president's salary was $75,000 per year, so over two years that's $150,000. He deposited $250,000, which is $100,000 more than his salary. The corporation is trying to show that he had extra money, suggesting embezzlement. The vice president denied embezzlement. The banker's testimony is offered to show that he deposited a large sum, which is circumstantial evidence that he had money from embezzlement. But is it admissible? Consider relevance: Evidence is relevant if it has any tendency to make a fact more or less probable. Here, the fact is whether he embezzled. The deposits of $250,000 when his salary was only $150,000 suggests he had other income, possibly from embezzlement. That is relevant. However, there might be other legitimate sources, but that goes to weight, not admissibility. Option D says inadmissible because deposits could have come from legitimate sources. That is not a proper basis for exclusion; it's a matter for the jury to consider. So D is likely incorrect.

Option C: prejudicial effect substantially outweighs probative value. Under FRE 403, relevant evidence may be excluded if its probative value is substantially outweighed by danger of unfair prejudice. Here, the evidence is highly probative: it shows he deposited more than his salary. The prejudicial effect might be that the jury might assume the excess is from embezzlement, but that's exactly what it's offered to prove. There is no apparent unfair prejudice like inflaming emotions. So likely not substantially outweighed. So C is probably incorrect.

Now between A and B: Is it admissible as circumstantial evidence of guilt? Or admissible to impeach? The corporation called the vice president as an adverse witness. They are allowed to cross-examine him. They then call a banker to show deposits. This is substantive evidence, not just impeachment. The banker's testimony is not being used to contradict the vice president's denial directly; it's evidence that he had extra money, which tends to show he embezzled. That is circumstantial evidence of the fact in issue. So it is admissible as substantive evidence. Option A says "admissible as circumstantial evidence of the vice president's guilt." That seems correct. Option B says "admissible to impeach the vice president." Impeachment would be to attack his credibility. The banker's testimony does not directly contradict his testimony? He denied embezzlement. The deposits show he had money, which is inconsistent with his denial? Actually, it is circumstantial evidence that he embezzled, so it contradicts his denial. So it could also be used to impeach him by showing he lied or is mistaken. But the primary purpose is substantive evidence. However, the question asks: "The banker's testimony is" and gives options. Usually, evidence that is relevant and not otherwise inadmissible is admissible. Both A and B could be true, but we need the single best answer. In MBE, often they want the most precise or correct characterization. Option A says it's admissible as circumstantial evidence of guilt. That is a proper basis. Option B says admissible to impeach. But is it impeachment? Impeachment typically involves attacking the witness's character for truthfulness, or showing bias, or prior inconsistent statements, or contradiction. Here, the banker's testimony does not directly contradict any specific statement by the vice president? The vice president denied embezzlement. The deposits show he had extra money, which is circumstantial evidence that he did embezzle, so it contradicts his denial. That is a form of impeachment by contradiction. However, when a party calls an adverse witness, they can impeach that witness. But the evidence is also substantive. Under FRE, evidence that is admissible for one purpose is not excluded because it is also admissible for another. But the question likely expects that the testimony is admissible as substantive evidence, not merely impeachment. Option D is clearly wrong. Option C is weak. So A is the best.

But let's think: Is there any rule that evidence of wealth or deposits is inadmissible to show propensity? No, it's not character evidence; it's direct evidence of the crime (embezzlement) because it shows he had money that he shouldn't have. So it's relevant. Also, it's not hearsay because it's a bank record or testimony of a banker about deposits. So it's admissible.

Thus, answer is likely A.

However, some might argue that it's admissible to impeach because the vice president testified that he didn't embezzle, and the deposits show he had extra money, which contradicts his testimony. But that is also substantive. The question might be testing the distinction between impeachment and substantive evidence. Since the corporation is trying to prove its case, they want the evidence for its truth. So A is more directly on point.

I'll go with A.

Final Answer Option: A</think>The banker's testimony is relevant circumstantial evidence that the vice president had income beyond his salary, which tends to prove embezzlement. It is not inadmissible merely because deposits could have legitimate sources (that goes to weight, not admissibility), nor is its probative value substantially outweighed by unfair prejudice. While it may also impeach the vice president's denial, its primary purpose is substantive evidence of guilt.

Final Answer Option: A
```
