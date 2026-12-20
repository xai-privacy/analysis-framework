# Question Evidence_014

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A defendant is tried for armed robbery of a bank. At the request of police, the teller who was robbed prepared a sketch bearing a strong likeness to the defendant, but the teller died in an automobile accident before the defendant was arrested. At trial the prosecution offers the sketch. The sketch is

Options:
A. admissible as an identification of a person after perceiving him.
B. admissible as past recollection recorded.
C. inadmissible as hearsay not within any exception.
D. inadmissible as an opinion of the teller.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given a question about evidence: a sketch prepared by a teller who was robbed, at police request, bearing a strong likeness to the defendant. The teller died before arrest. At trial, prosecution offers the sketch. We need to determine if it's admissible and under what theory.

Options:
A. admissible as an identification of a person after perceiving him.
B. admissible as past recollection recorded.
C. inadmissible as hearsay not within any exception.
D. inadmissible as an opinion of the teller.

We need to analyze under the Federal Rules of Evidence (or common law, as MBE typically follows FRE). The sketch is a drawing, which is a form of demonstrative evidence. It is essentially a depiction of the teller's memory. The teller is unavailable (dead). The sketch is being offered to prove that the defendant is the robber (i.e., the truth of the matter asserted: that the defendant looks like the robber). That is hearsay if it is an assertion. A sketch is a nonverbal assertion, so it is hearsay if offered for its truth. But there are exceptions.

Option A: "admissible as an identification of a person after perceiving him." This sounds like a hearsay exception for identification. Under FRE 801(d)(1)(C), a prior statement of identification is not hearsay if the declarant testifies and is subject to cross-examination. But here the declarant (teller) is dead, so not testifying. So that rule does not apply. There is also a common law exception for identification? Actually, prior identification is often admissible as substantive evidence if the declarant is available for cross-examination. But if unavailable, it might fall under a hearsay exception like excited utterance or present sense impression? But here it's a sketch made at police request, likely after the event, not contemporaneous. So not excited utterance. Also, it's not a statement made for medical diagnosis, etc. So likely not admissible under that.

Option B: "admissible as past recollection recorded." Past recollection recorded is a hearsay exception (FRE 803(5)) that requires: (1) the witness had personal knowledge; (2) the record was made or adopted when the matter was fresh in memory; (3) the record accurately reflects the knowledge; and (4) the witness cannot now testify fully and accurately. But the witness must be available to testify that the record was accurate when made. Here, the teller is dead, so cannot testify. However, the exception for past recollection recorded typically requires the witness to be available to testify that the record was accurate. If the witness is unavailable, some courts might allow it under the residual exception? But generally, past recollection recorded requires the witness to be on the stand to adopt the record. Since the teller is dead, the sketch cannot be admitted as past recollection recorded because there is no one to authenticate it or testify that it was accurate. So B is likely incorrect.

Option C: "inadmissible as hearsay not within any exception." This seems plausible because the sketch is hearsay (an out-of-court assertion offered for its truth) and no exception applies. The teller is unavailable, but there is no specific hearsay exception for sketches. There might be a residual exception (FRE 807) but it's rarely used and requires notice and that the statement has equivalent circumstantial guarantees of trustworthiness. A sketch made at police request might be reliable? But not necessarily. The question likely expects that it is hearsay and no exception applies.

Option D: "inadmissible as an opinion of the teller." This is about opinion testimony. Lay opinion is allowed if rationally based on perception and helpful. But here the sketch is not testimony; it's an out-of-court statement. The opinion objection might be that it's a lay opinion, but that's not the main issue; the main issue is hearsay. Also, a sketch is essentially a depiction of the teller's memory, which is like a statement of identification. It might be considered opinion, but the hearsay issue is more fundamental. Typically, a sketch is admissible if it is used to illustrate a witness's testimony, but if the witness is unavailable, it's hearsay. So D is not the best answer.

I recall that under the Federal Rules, a prior identification is not hearsay only if the declarant testifies and is subject to cross-examination. Since the teller is dead, that doesn't apply. There is also a common law exception for "past recollection recorded" but it requires the witness to be available to testify that the record was accurate when made. So that doesn't apply. Therefore, the sketch is hearsay and no exception applies. So answer is C.

But let's double-check: Some jurisdictions might allow a sketch as a "present sense impression" if made contemporaneously? But here it was made at police request, likely after the event. Not contemporaneous. Also, it could be an "excited utterance" if made under stress? But it's a sketch, not a statement, and it's made later. So no.

Thus, the best answer is C.

Final Answer Option: C</think>The sketch is an out-of-court assertion (nonverbal) offered to prove the truth of the matter—that the defendant resembles the robber. Since the teller is deceased and cannot testify, the sketch constitutes hearsay. No hearsay exception applies: it is not a prior identification under Federal Rule 801(d)(1)(C) because the declarant is unavailable for cross-examination; it does not qualify as past recollection recorded under Rule 803(5) because the declarant cannot authenticate or adopt the record; and it is not a present sense impression or excited utterance. Thus, the sketch is inadmissible hearsay.

Final Answer Option: C
```
