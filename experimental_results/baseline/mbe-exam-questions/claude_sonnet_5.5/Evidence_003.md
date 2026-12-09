# Question Evidence_003

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA leading question is LEAST likely to be permitted over objection when\n\nOptions:\nA. asked on cross-examination of an expert witness.\nB. asked on direct examination of a young child.\nC. asked on direct examination of a disinterested eyewitness.\nD. related to preliminary matters such as the name or occupation of the witness.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
Under FRE 611(c), leading questions should not be used on direct examination except as needed to develop the witness's testimony. Courts allow them on cross-examination, and on direct for preliminary matters, for young children, for witnesses with difficulty communicating, for hostile or adverse witnesses, and to refresh recollection.

- **A.** Leading questions on cross-examination of an expert are ordinarily permitted, so this is not the answer.
- **B.** A young child is a classic exception, because the court has discretion to allow leading when the witness has difficulty communicating. This is likely permitted.
- **C.** A disinterested eyewitness called on direct is a friendly, non-hostile witness with no communication difficulty, so no exception applies. Leading would be improper over objection.
- **D.** Preliminary matters such as name or occupation are a recognized exception, so leading is permitted.

The leading question is least likely to be permitted in C.

Final Answer Option: C
```
