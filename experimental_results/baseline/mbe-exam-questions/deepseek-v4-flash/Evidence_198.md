# Question Evidence_198

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
At a trial of a contract dispute, the plaintiff offered to testify to what the defendant said in a private conversation between the two of them, which the plaintiff had secretly recorded on an audiotape that she did not offer in evidence. Is the plaintiff's testimony admissible?

Options:
A. Yes, because the plaintiff has personal knowledge of the statement of a party-opponent.
B. Yes, because the original document rule does not apply to audiotapes.
C. No, because the statement must be proved by introduction of the audiotape itself.
D. No, because of the plaintiff's deception, even if the recording was not illegal.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are asked: "At a trial of a contract dispute, the plaintiff offered to testify to what the defendant said in a private conversation between the two of them, which the plaintiff had secretly recorded on an audiotape that she did not offer in evidence. Is the plaintiff's testimony admissible?" Options: A, B, C, D.

We need to analyze under evidence law, specifically Federal Rules of Evidence (or common law, as MBE typically follows FRE). The issue: plaintiff wants to testify about what defendant said. The conversation was secretly recorded, but the recording is not offered. The testimony is about the defendant's statement. The defendant is a party-opponent. So the statement is an admission by a party-opponent, which is not hearsay (FRE 801(d)(2)). The plaintiff has personal knowledge? She was a participant, so she has personal knowledge. So her testimony is generally admissible. But there is a twist: she secretly recorded it, and she did not offer the tape. Does the "original document rule" (best evidence rule) require the original recording? The best evidence rule applies when a party seeks to prove the content of a writing, recording, or photograph. FRE 1002: "An original writing, recording, or photograph is required in order to prove its content unless these rules or a federal statute provides otherwise." But here, the plaintiff is not trying to prove the content of the recording; she is testifying to what she heard. The recording is merely a record of the conversation, but the conversation itself is an oral statement. The best evidence rule applies to proving the content of a writing or recording. If the witness testifies from memory, that is generally allowed even if there is a recording. However, there is a nuance: if the witness is testifying about the contents of a recording, the original might be required. But here, she is testifying about the oral statement itself. The recording is not being used to prove the statement; it's just a record. The best evidence rule does not require the original of a recording when the witness is testifying from personal knowledge of the event. See, e.g., FRE 1002 advisory committee notes: "The rule does not apply to testimony that a person heard a statement, even if that statement was recorded." So option C says "No, because the statement must be proved by introduction of the audiotape itself." That is likely incorrect because the best evidence rule does not require the tape if the witness has personal knowledge.

Option D: "No, because of the plaintiff's deception, even if the recording was not illegal." Deception in secretly recording? Generally, evidence obtained illegally may be excluded under certain circumstances, but here the recording was not illegal (as stated). Even if it were illegal, the exclusionary rule does not typically apply in civil cases? But the question says "even if the recording was not illegal." So deception alone does not make testimony inadmissible. There is no general rule that testimony is inadmissible because the witness secretly recorded the conversation. So D is likely wrong.

Option B: "Yes, because the original document rule does not apply to audiotapes." That is a misstatement: the original document rule (best evidence rule) does apply to audiotapes (FRE 1001 defines "recordings" as within the rule). But the rule does not require the original if the witness is testifying from personal knowledge. So B is incorrect because it says the rule does not apply to audiotapes, which is false; it does apply, but not in this situation.

Option A: "Yes, because the plaintiff has personal knowledge of the statement of a party-opponent." That seems correct. The plaintiff was a participant, so she has personal knowledge. The statement is an admission by a party-opponent, so it's not hearsay. There is no best evidence rule issue because she is testifying from memory. So her testimony is admissible. However, there might be a concern about the secret recording: does it affect admissibility? Some jurisdictions might have rules about illegally obtained evidence, but the question says "secretly recorded" but not illegal. So it's not a violation of any law. Even if it were illegal, the exclusionary rule generally does not apply to private parties in civil cases. So A is the best answer.

Thus, answer is A.

Final Answer Option: A</think>The plaintiff's testimony is admissible because she has personal knowledge of the defendant's statement, which qualifies as an admission by a party-opponent and is therefore not hearsay. The best evidence rule does not require the original audiotape when a witness testifies from personal knowledge of the oral statement, and the secret recording, being legal, does not render the testimony inadmissible.

Final Answer Option: A
```
