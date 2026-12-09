# Question Evidence_071

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nIn a civil suit by the plaintiff against the defendant, the defendant called a chemist as an expert witness and asked him a number of questions about his education and experience in chemistry. Over the plaintiff's objection that the witness was not shown to be qualified in chemistry, the trial court permitted the witness to testify as to his opinion in response to a hypothetical question. On cross-examination, the plaintiff asked the witness if he had failed two chemistry courses while doing his graduate work. The answer should be\n\nOptions:\nA. admitted, because it is relevant to the weight to be given to the witness' testimony.\nB. admitted, because specific acts bearing on truthfulness may be inquired about on cross-examination.\nC. excluded, because the court has determined that the witness is qualified to testify as an expert.\nD. excluded, because the witness's character has not been put in issue.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question. Once the court rules that a witness is qualified as an expert, the opposing party may still cross-examine on the witness's qualifications. That inquiry goes to the weight the jury gives the testimony, not to its admissibility. Asking whether the witness failed two chemistry courses in graduate school is therefore proper cross-examination on the expert's competence, and the answer should be admitted.

Option B is wrong because failing courses has nothing to do with truthfulness. Option C is wrong because the court's qualification ruling does not bar cross-examination on credibility and weight. Option D is wrong because the question is not about character evidence. It attacks the witness's expertise.

Final Answer Option: A
```
