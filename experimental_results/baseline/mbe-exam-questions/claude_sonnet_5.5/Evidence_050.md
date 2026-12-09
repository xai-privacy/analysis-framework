# Question Evidence_050

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant, who was charged with the crime of assaulting the plaintiff, admitted striking the plaintiff but claimed to have acted in self-defense when he was attacked by the the plaintiff, who was drunk and belligerent after a football game. On cross-examination of the defendant's employer, the state's attorney asked the employer if he had heard that the defendant often engaged in fights and brawls. The trial judge should rule the question\n\nOptions:\nA. not objectionable, because evidence of the defendant's previous fights and brawls may be used to prove his guilt.\nB. not objectionable, because it tests the employer's knowledge of the defendant's reputation.\nC. objectionable, because it seeks to put into evidence separate, unrelated offenses.\nD. objectionable, because no specific time or incidents are specified and inquired about.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question. The setup omits one detail: the employer was presumably called as a character witness who testified that the defendant is a peaceable person. The question as written doesn't say so, but the "have you heard" form is the standard way to cross-examine a character witness about specific instances of conduct.

Under FRE 405(a), once a character witness testifies to the defendant's character, the prosecution may test that testimony on cross-examination by asking about relevant specific instances of conduct ("have you heard…"). The purpose is to test the witness's knowledge and the basis for the opinion, not to prove the conduct itself.

Option A is wrong because the evidence cannot be used substantively to prove guilt. Option C is wrong because specific acts are allowed on cross of a character witness. Option D is wrong because there is no requirement of a specific time or incident in the question, although a good-faith basis is required. Option B is the best choice: the question tests the employer's knowledge of the defendant's reputation. The "have you heard" question is a recognized form of testing reputation knowledge.

The question is imperfect because the "fights and brawls" phrasing is general, but of the choices, B is the best answer.

Final Answer Option: B
```
