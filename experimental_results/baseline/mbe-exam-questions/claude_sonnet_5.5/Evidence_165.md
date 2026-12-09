# Question Evidence_165

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nAt the defendant's trial for burglary, one of the defendant's friends supported the defendant's alibi that they were fishing together at the time of the crime. On cross-examination, the friend was asked whether his statement on a credit card application that he had worked for his present employer for the last five years was false. The friend denied that the statement was false. The prosecutor then calls a witness, the manager of the company for which the friend works, to testify that although the friend had been first employed five years earlier and is now employed by the company, there had been a three-year period during which he had not been so employed. The testimony of the witness is\n\nOptions:\nA. admissible, in the judge's discretion, because the friend's credibility is a fact of major consequence to the case.\nB. admissible, as a matter of right, because the friend \"opened the door\" by his denial on cross-examination.\nC. inadmissible, because whether the friend lied in his application is a matter that cannot be proved by extrinsic evidence.\nD. inadmissible, because the misstatement by the friend could have been caused by a misunderstanding of the application form.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a well-known MBE question. Under FRE 608(b), specific instances of conduct probative of untruthfulness may be inquired into on cross-examination, but extrinsic evidence cannot be used to prove them. A false statement on a credit card application is probative of untruthfulness. The cross-examiner is stuck with the friend's denial and cannot call the manager to contradict it.

Option A is wrong because the testimony is extrinsic evidence of a collateral matter. Credibility is always relevant, but 608(b) bars extrinsic proof of specific instances, so judicial discretion does not make it admissible.

Option B is wrong because there is no "opening the door" right to extrinsic evidence of a collateral matter. The denial does not change the 608(b) bar.

Option C is correct. Extrinsic evidence cannot be used to prove specific instances of conduct bearing on truthfulness.

Option D is wrong because the possibility of misunderstanding goes to weight, not admissibility. The real reason for exclusion is the extrinsic evidence rule.

Final Answer Option: C
```
