# Question Evidence_073

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant for nonpayment of a personal loan to the defendant, as evidenced by the defendant's promissory note to the plaintiff. The plaintiff called a witness to testify that he knows the defendant's handwriting and that the signature on the note is the defendant's. On direct examination, to identify himself, the witness gave his name and address and testified that he had been employed by a roofing company for seven years. During presentation of the defendant's case, the defendant called a witness to testify that she is the roofing company's personnel manager and that she had determined, by examining the company's employment records, that the witness had worked there only three years. The trial judge should rule that witness' testimony is\n\nOptions:\nA. inadmissible, because it is not the best evidence.\nB. inadmissible, because it is impeachment on a collateral question.\nC. admissible as evidence of a regularly conducted activity.\nD. admissible as tending to impeach the witness' credibility.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether the defendant may call a second witness, the personnel manager, to contradict the plaintiff's witness on how long he worked for the roofing company. The plaintiff's witness mentioned his employment only to identify himself. The area of law is evidence: impeachment, specifically extrinsic evidence on a collateral matter, with secondary issues of the best evidence rule and the business records hearsay exception.

**Step 2 — Rule**
- Under the collateral matter rule, a witness may be impeached by contradiction, but extrinsic evidence may not be used to contradict the witness on a collateral matter. A matter is collateral if it is not relevant to a substantive issue in the case and could not be independently proved for a purpose other than contradiction. The cross-examiner is stuck with the witness's answer, though he may ask about the matter on cross.
- Exceptions allow extrinsic evidence for bias, interest, or motive, for prior convictions, for lack of capacity (sensory or mental), and for prior inconsistent statements on non-collateral matters. Specific character for untruthfulness may be probed on cross, but extrinsic proof is barred under FRE 608(b).
- Best evidence rule (FRE 1002): applies when proving the content of a writing, recording, or photograph. It does not apply merely because a document exists that is related to the fact.
- Business records exception (FRE 803(6)): this is a hearsay exception for records of regularly conducted activity. It is relevant only if admissibility is otherwise proper.

**Step 3 — Application**
- The length of the witness's employment with the roofing company was mentioned only for identification. It has no bearing on the note, on the signature, or on his familiarity with the defendant's handwriting. It is a collateral matter.
- The personnel manager's testimony is extrinsic evidence offered to show that the witness misstated his employment history. That would suggest a lack of truthfulness, but it is an attack on a collateral point. This is the classic scenario in which the extrinsic evidence is barred.
- Best evidence (Option A): the manager is testifying to what she learned from reviewing records, which is a matter the best evidence rule might touch. But the rule is not the principal obstacle here. The evidence fails because it is collateral.
- Regularly conducted activity (Option C): the records might satisfy the hearsay exception, but that does not cure the relevance and collateral problem. The testimony is also not clearly offered as a business record.
- Option D: the testimony does tend to impeach, but impeachment by extrinsic evidence on a collateral matter is not allowed.

**Step 4 — Conclusion**
The testimony is inadmissible because it is extrinsic impeachment on a collateral matter. Option B is correct. Option A is wrong because the best evidence rule is not the controlling problem. Option C is wrong because satisfying a hearsay exception does not overcome the collateral matter bar. Option D is wrong because impeachment by contradiction is limited to non-collateral matters.

Final Answer Option: B
```
