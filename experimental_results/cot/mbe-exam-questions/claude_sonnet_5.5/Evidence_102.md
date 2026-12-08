# Question Evidence_102

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant for damages for back injuries received in a car wreck. The defendant disputed the damages and sought to prove that the plaintiff's disability, if any, resulted from a childhood horseback riding accident. The plaintiff admitted to the childhood accident but contended it had no lasting effect. The plaintiff calls an orthopedist who had never examined the plaintiff and poses to the physician a hypothetical question as to the cause of the disability that omits any reference to the horseback riding accident. The question was not provided to opposing counsel before trial. The best ground for objecting to this question would be that\n\nOptions:\nA. the physician lacked firsthand knowledge concerning the plaintiff's condition.\nB. the hypothetical question omitted a clearly significant fact.\nC. hypothetical questions are no longer permitted.\nD. sufficient notice of the hypothetical question was not given to opposing counsel before trial.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether an objection can be made to a hypothetical question posed to an expert witness at trial when the question omits a significant fact. The governing area is expert testimony under the Federal Rules of Evidence (Rules 702–705) and the common-law rules on hypothetical questions.

**Step 2 — Rule**
- Under FRE 703, an expert may base an opinion on facts or data that the expert has personally observed or that were made known to the expert at or before the hearing. Personal knowledge of the underlying facts is not required.
- Under FRE 705, an expert may give an opinion without first testifying to the underlying facts or data, unless the court requires otherwise. Cross-examination can expose those facts.
- Hypothetical questions are permitted but not required. The facts assumed in the question must be supported by evidence in the record. The traditional view is that a hypothetical may not omit significant facts so as to mislead the jury, and that omission is a ground for objection, because the opinion would lack foundation or be misleading.
- Nothing in the rules requires advance notice to opposing counsel of the questions to be asked at trial. Disclosure obligations concern expert reports and opinions in discovery, not the wording of trial questions.

**Step 3 — Application**
- Option A: The physician never examined the plaintiff, but Rule 703 allows an opinion based on facts made known at trial, such as through a hypothetical. Lack of firsthand knowledge is therefore not a valid objection.
- Option B: The defendant's whole theory is that the childhood horseback accident caused the disability. The plaintiff admitted the accident occurred, so it is a fact in evidence. A hypothetical on causation that leaves it out is misleading and incomplete. This is a valid objection, though under the modern rules the omission may be exposed on cross-examination.
- Option C: Hypothetical questions are still permitted. Rule 705 relaxed the requirement but did not abolish them.
- Option D: No rule requires that a hypothetical question be disclosed to opposing counsel before trial.

**Step 4 — Conclusion**
Option B is the best objection because the question omits a clearly significant fact that is in evidence and bears directly on causation, which makes the question misleading.

- A fails because Rule 703 does not require firsthand knowledge.
- C fails because hypotheticals remain permissible.
- D fails because there is no pretrial notice requirement for trial questions.

Final Answer Option: B
```
