# Question Evidence_172

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nIn a federal civil trial, the plaintiff wishes to establish that, in a state court, the defendant had been convicted of fraud, a fact that the defendant denies. Which mode of proof of the conviction is LEAST likely to be permitted?\n\nOptions:\nA. A certified copy of the judgment of conviction, offered as a self-authenticating document.\nB. Testimony of the plaintiff, who was present at the time of the sentence.\nC. Testimony by a witness to whom the defendant made an oral admission that he had been convicted.\nD. Judicial notice of the conviction, based on the court's telephone call to the clerk of the state court, whom the judge knows personally.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This question asks which mode of proving a fraud conviction is least likely to be allowed in federal court.

**Option A.** A certified copy of a judgment of conviction is self-authenticating under FRE 902(4) as a certified copy of a public record. It is also admissible under the hearsay exception for judgments of previous conviction, FRE 803(22), which covers felony convictions (crimes punishable by death or imprisonment over one year) offered to prove any fact essential to the judgment. Fraud is typically a felony, so this method is likely permitted.

**Option B.** The plaintiff's testimony that he was present at sentencing is based on personal knowledge. It is not hearsay in the relevant sense, because he is describing what he saw and heard in court. The best evidence rule (FRE 1002) applies to proving the contents of a writing, but a conviction is an event, and a witness with personal knowledge may testify to it. This method is likely permitted.

**Option C.** The defendant's oral admission is a party-opponent statement under FRE 801(d)(2). The best evidence rule does not bar it, because FRE 1007 allows proof of contents through a party's admission, and in any case the rule does not apply to an event like a conviction. This method is likely permitted.

**Option D.** Judicial notice under FRE 201 requires a fact that is not subject to reasonable dispute because it is generally known or can be accurately and readily determined from sources whose accuracy cannot reasonably be questioned. A court record can qualify. But here the judge would rely on a telephone call to a clerk the judge knows personally. That is arguably a source whose accuracy is reliable, and courts may take judicial notice of other court records. The problem is that the judge's personal acquaintance with the clerk suggests private, extra-record knowledge, and an informal phone call is not a recognized method of verifying the fact. The defendant also disputes the conviction, though a dispute alone does not prevent notice. Of the four methods, this one is the most questionable and the least likely to be permitted.

**Final Answer Option: D**
```
