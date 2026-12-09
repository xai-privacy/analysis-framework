# Question Evidence_146

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA corporation sued its former vice president for return of $230,000 that had been embezzled during the previous two years. Called by the corporation as an adverse witness, the vice president testified that his annual salary had been $75,000, and he denied the embezzlement. The corporation calls a banker to show that, during the two-year period, the vice president had deposited $250,000 in his bank account. The banker's testimony is\n\nOptions:\nA. admissible as circumstantial evidence of the vice president's guilt.\nB. admissible to impeach the vice president.\nC. inadmissible, because its prejudicial effect substantially outweighs its probative value.\nD. inadmissible, because the deposits could have come from legitimate sources.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question. The vice president earned $75,000 a year, or $150,000 over two years, yet deposited $250,000 in that period. The excess deposits make it more likely that he had unexplained income, which tends to show he embezzled. That is circumstantial evidence of guilt, and it clears the low relevance threshold of FRE 401. It need not be conclusive.

**Option A:** Correct. The deposits are relevant circumstantial evidence of embezzlement.

**Option B:** Impeachment would require contradicting something the witness said on a material point. He said only that his salary was $75,000 and that he did not embezzle. The deposits do not directly contradict the salary testimony, since the deposits may have come from other sources. The evidence is mainly substantive, so A is the better answer.

**Option C:** The evidence is probative, and it is not unfairly prejudicial in the FRE 403 sense. Evidence of wealth is prejudicial only in particular settings, and here it goes directly to the issue.

**Option D:** The possibility of legitimate sources goes to weight, not admissibility.

Final Answer Option: A
```
