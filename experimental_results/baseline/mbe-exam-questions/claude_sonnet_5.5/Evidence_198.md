# Question Evidence_198

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nAt a trial of a contract dispute, the plaintiff offered to testify to what the defendant said in a private conversation between the two of them, which the plaintiff had secretly recorded on an audiotape that she did not offer in evidence. Is the plaintiff's testimony admissible?\n\nOptions:\nA. Yes, because the plaintiff has personal knowledge of the statement of a party-opponent.\nB. Yes, because the original document rule does not apply to audiotapes.\nC. No, because the statement must be proved by introduction of the audiotape itself.\nD. No, because of the plaintiff's deception, even if the recording was not illegal.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The key issue is the best evidence rule (FRE 1002), which requires the original recording only when a party is trying to prove the contents of the recording. It does not apply when a witness testifies from personal knowledge about a conversation, even if that conversation was also recorded. Here the plaintiff is testifying to what the defendant said in a conversation she heard firsthand. She is not testifying to what the tape contains, so the rule does not apply. The existence of the recording does not make the testimony inadmissible.

The defendant's statement is also a party-opponent admission. Under FRE 801(d)(2) it is not hearsay when offered against the defendant. The plaintiff's personal knowledge satisfies FRE 602.

Option C is wrong because the testimony does not have to be proved through the tape.

Option D is wrong because the secret recording is not a ground for excluding her testimony. She did not obtain her knowledge through the recording, and the recording was not illegal.

Option B is inaccurate as stated. The best evidence rule covers "recordings" under FRE 1001, so it can apply to audiotapes. It simply does not apply here because the plaintiff is not proving the tape's contents.

Option A states the correct reason: personal knowledge of a party-opponent's statement.

Final Answer Option: A
```
