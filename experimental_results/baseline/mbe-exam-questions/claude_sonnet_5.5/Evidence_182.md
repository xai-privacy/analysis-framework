# Question Evidence_182

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nAt the defendant's trial for a gang-related murder, the prosecution introduced, as former testimony, a statement by a gang member who testified against the defendant at a preliminary hearing and has now invoked his privilege against self-incrimination. If the defendant now seeks to impeach the credibility of the gang member, which of the following is the court most likely to admit?\n\nOptions:\nA. Evidence that the gang member had three misdemeanor convictions for assault.\nB. Testimony by a psychologist that persons with the gang member's background have a tendency to fabricate.\nC. Testimony by a witness that at the time the gang member testified, he was challenging the defendant's leadership role in the gang.\nD. Testimony by a witness that the gang member is a cocaine dealer.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The gang member's former testimony comes in under FRE 804(b)(1), and under FRE 806 the declarant's credibility may be attacked as if he had testified live. The question is which impeachment evidence is admissible.

**Option A:** Misdemeanor assault convictions are not admissible under Rule 609. Rule 609 allows only felonies (punishable by more than a year) or crimes involving dishonest acts or false statements. Assault is not a crime of dishonesty, so this is out.

**Option B:** A psychologist's testimony that people with the gang member's background tend to fabricate is improper. Expert opinion on a group tendency to lie is not admissible. Character for truthfulness may be shown only by reputation or opinion testimony about the particular witness, and an expert's group-based opinion is not that. It is also unreliable and invades the jury's role.

**Option C:** Evidence that the gang member was challenging the defendant's leadership when he testified shows bias or motive to fabricate. Bias is always a proper subject of impeachment and is not limited by Rule 608 or 609. It is relevant because he had a motive to testify against the defendant. Extrinsic evidence is allowed to prove bias. This is admissible.

**Option D:** Being a cocaine dealer is a specific bad act that is not probative of truthfulness. It is inadmissible under Rule 608(b), and extrinsic evidence is barred in any case.

The best answer is C.

Final Answer Option: C
```
