# Question Evidence_073

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for nonpayment of a personal loan to the defendant, as evidenced by the defendant's promissory note to the plaintiff. The plaintiff called a witness to testify that he knows the defendant's handwriting and that the signature on the note is the defendant's. On direct examination, to identify himself, the witness gave his name and address and testified that he had been employed by a roofing company for seven years. During presentation of the defendant's case, the defendant called a witness to testify that she is the roofing company's personnel manager and that she had determined, by examining the company's employment records, that the witness had worked there only three years. The trial judge should rule that witness' testimony is\n\nOptions:\nA. inadmissible, because it is not the best evidence.\nB. inadmissible, because it is impeachment on a collateral question.\nC. admissible as evidence of a regularly conducted activity.\nD. admissible as tending to impeach the witness' credibility.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic MBE question on impeachment by extrinsic evidence of a collateral matter.

The plaintiff's witness authenticated the defendant's signature, and the length of his employment with the roofing company has no bearing on the issues in the case. It was mentioned only to identify him. Extrinsic evidence cannot be used to contradict a witness on a collateral matter, meaning one that is not relevant to the substantive issues and could not be shown independently of the contradiction. The defendant's personnel manager would be offering extrinsic evidence to contradict the witness on exactly that kind of point, so the testimony should be excluded.

Option A fails because the best evidence rule applies when the contents of a writing are being proved. Here the manager testifies from her review of the records, and in any event the rule is not the main issue.

Option C fails because, although business records might be admissible under the hearsay exception, the problem is not hearsay. The exclusion rests on collateral impeachment, so the business-records exception does not rescue the testimony.

Option D fails because, although the testimony does tend to impeach credibility, extrinsic impeachment is limited to non-collateral matters. Employment length is not about bias, prior convictions, or capacity, which are the matters that can be proved extrinsically. It is just background.

Option B is correct.

Final Answer Option: B
```
