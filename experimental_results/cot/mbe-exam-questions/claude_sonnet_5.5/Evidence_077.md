# Question Evidence_077

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA witness in a contract case testified on direct examination that four people attended a meeting. When asked to identify them, she gave the names of three but was unable to remember the name of the fourth person. The attorney who called her as a witness seeks to show her his handwritten notes of the part of his pretrial interview with her in which she provided all four names. The trial court is likely to consider the showing of the notes taken as\n\nOptions:\nA. a proper attempt to introduce recorded recollection.\nB. a proper attempt to refresh the witness's recollection.\nC. an improper attempt to lead the witness.\nD. an improper attempt to support the witness's credibility.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether an attorney may show a witness his own handwritten notes of a pretrial interview to help her recall a name she has forgotten on direct examination. The governing area is the law of evidence, specifically present recollection refreshed (FRE 612), recorded recollection (FRE 803(5)), leading questions (FRE 611(c)), and bolstering credibility.

**Step 2 — Rule**
- **Refreshing recollection (FRE 612 and common law):** Any item, including a document the witness did not write, may be used to jog a witness's memory. The item need not be admissible and need not be authored or adopted by the witness. The witness must then testify from refreshed memory, not by reading the item. The adverse party may inspect the item, cross-examine on it, and introduce relevant portions.
- **Recorded recollection (FRE 803(5)):** This is a hearsay exception. Requirements are:
  - the record concerns a matter the witness once knew about;
  - the witness now cannot recall well enough to testify fully and accurately;
  - the record was made or adopted by the witness when the matter was fresh in memory; and
  - the record accurately reflects the witness's knowledge.

  If admitted, the record may be read into evidence but not received as an exhibit unless offered by the adverse party.
- **Leading questions (FRE 611(c)):** Leading questions are generally not allowed on direct, except as necessary to develop testimony. Showing a document is not itself a question.
- **Bolstering:** Credibility may not be supported until it has been attacked.

**Step 3 — Application**
- The witness cannot remember the fourth name, which is the classic situation for refreshing memory.
- The attorney only seeks to *show* her the notes, not to read them into evidence. That is the refreshing technique, and the notes do not need to be admissible.
- Recorded recollection (A) does not fit. The notes were the attorney's, not made or adopted by the witness. Nothing shows she verified their accuracy. The attorney is also not offering the notes as evidence, only showing them to her.
- Leading (C) does not fit. Showing a writing is not suggesting an answer in a question. The witness must still supply the name from her own refreshed memory.
- Bolstering (D) does not fit. Her credibility has not been attacked, and she is not being rehabilitated. She is simply being helped to complete her testimony.

**Step 4 — Conclusion**
The court will likely treat the showing of the notes as a proper attempt to refresh the witness's recollection. Option A fails because the witness did not make or adopt the notes and they are not being offered as a hearsay exception. Option C fails because showing a document is not a leading question. Option D fails because no credibility attack has occurred and the purpose is to refresh memory, not to bolster.

Final Answer Option: B
```
