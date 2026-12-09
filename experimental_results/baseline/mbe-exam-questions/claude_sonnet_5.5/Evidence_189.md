# Question Evidence_189

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nThe defendant, a young doctor, is charged with falsely claiming deductions on her federal income tax return. At trial, a witness testified for the defendant that she has a reputation in the community for complete honesty. After a sidebar conference at which the prosecutor gave the judge a record showing that the defendant's medical school had disciplined her for altering her transcript, the prosecutor proposes to ask the witness on cross-examination: \"Have you ever heard that the defendant falsified her medical school transcript?\" Is the prosecutor's question proper?\n\nOptions:\nA. No, because it calls for hearsay not within any exception.\nB. No, because its minimal relevance on the issue of income tax fraud is substantially outweighed by the danger of unfair prejudice.\nC. Yes, because an affirmative answer will be probative of the defendant's bad character for honesty and, therefore, her guilt.\nD. Yes, because an affirmative answer will impeach the witness's credibility.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic character-witness cross-examination problem under FRE 405(a). When a character witness testifies to the defendant's reputation, the prosecutor may ask "Have you heard...?" questions about specific instances of conduct. The purpose is to test the witness's knowledge and the weight of the testimony. The prosecutor needs a good-faith basis, which the disciplinary record shown at sidebar provides. The conduct (falsifying a transcript) is relevant to the trait testified about, honesty.

Option A is wrong because the question is not offered for the truth of the matter. It tests the witness's knowledge of the reputation, so it is not hearsay.

Option B is wrong because the 403 balancing is not the issue here. The question is a standard, permitted form of cross-examination, and the conduct is directly relevant to honesty.

Option C is wrong because the answer is not substantive evidence of the defendant's bad character or guilt. The question goes only to the witness's credibility and the weight of the testimony, and the jury receives a limiting instruction.

Option D is correct. The question is proper because it impeaches the witness's credibility and the reliability of the reputation testimony. If the witness has not heard of the incident, the reputation testimony may be less well-founded. If the witness has heard of it, the witness's standard of "complete honesty" is questionable.

Final Answer Option: D
```
