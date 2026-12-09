# Question Evidence_021

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant was tried for the July 21 murder of a victim. The defendant called a witness to testify to his alibi. On cross-examination of the witness, the prosecution asked, \"Isn't it a fact that you are the defendant's first cousin?\" The question is\n\nOptions:\nA. proper, because it goes to bias.\nB. proper, because a relative is not competent to give reputation testimony.\nC. improper, because the question goes beyond the scope of direct examination.\nD. improper, because the evidence being sought is irrelevant.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
Under the Federal Rules of Evidence, a witness's bias is always relevant to credibility and may be explored on cross-examination (United States v. Abel). A family relationship between the witness and the defendant suggests a motive to favor the defendant, so the question is proper.

Option B is wrong because the witness is giving alibi testimony, not reputation testimony, and relatives are not incompetent as witnesses anyway.

Option C is wrong because cross-examination covers the subject matter of the direct examination and matters affecting credibility. Bias falls within credibility.

Option D is wrong because bias is relevant.

Final Answer Option: A
```
