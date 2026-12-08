# Question Evidence_003

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA leading question is LEAST likely to be permitted over objection when\n\nOptions:\nA. asked on cross-examination of an expert witness.\nB. asked on direct examination of a young child.\nC. asked on direct examination of a disinterested eyewitness.\nD. related to preliminary matters such as the name or occupation of the witness.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question asks in which situation a court is least likely to allow a leading question over objection. The governing area is the law of evidence, specifically the form of examination of witnesses (FRE 611(c)).

**Step 2 — Rule**
- Under FRE 611(c), leading questions should not be used on direct examination except as necessary to develop the witness's testimony. They are ordinarily permitted on cross-examination.
- Leading questions are allowed on direct in these situations:
  - preliminary or background matters, such as name and occupation;
  - a witness who is hostile, adverse, or identified with an adverse party;
  - a witness who has difficulty communicating, such as a young child, a person with limited understanding, or a frightened witness;
  - refreshing the memory of a witness who has exhausted recollection;
  - matters that are undisputed.
- The trial judge has broad discretion over the mode of examination.

**Step 3 — Application**
- A. Cross-examination of an expert: leading questions are the norm on cross, so this is permitted. It is not the answer.
- B. Direct examination of a young child: this is a recognized exception because the child has difficulty communicating, and courts commonly allow leading questions here. It is not the answer.
- C. Direct examination of a disinterested eyewitness: this witness is neither hostile, adverse, nor impaired, and the questions go to substantive matters. Nothing justifies leading, and the proponent is simply suggesting answers to a friendly, neutral witness. An objection would likely be sustained.
- D. Preliminary matters: leading is expressly allowed for background information such as name and occupation. It is not the answer.

**Step 4 — Conclusion**
Only option C involves direct examination of a witness who needs no special accommodation and who is not adverse, so the general prohibition on leading applies and the objection is most likely to be sustained. Options A, B, and D each fall within a standard exception or the general rule permitting leading on cross.

Final Answer Option: C
```
