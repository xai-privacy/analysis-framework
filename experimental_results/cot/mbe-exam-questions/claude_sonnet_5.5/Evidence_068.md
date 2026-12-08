# Question Evidence_068

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nIn a plaintiff's personal injury action, a physician who had no previous knowledge of the matter sat in court and heard all the evidence about the plaintiff's symptoms and conditions. The physician is called to give her opinion whether the plaintiff's injuries are permanent. May the physician so testify?\n\nOptions:\nA. Yes, provided she first identifies the data on which her opinion is based.\nB. Yes, because an expert may base her opinion on facts made known to her at the trial.\nC. No, because she has no personal knowledge of the plaintiff's condition.\nD. No, because permanence of injury is an issue to be decided by the jury.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether an expert witness with no prior knowledge of the case may give an opinion on the permanence of the plaintiff's injuries when her only basis is the evidence she heard in the courtroom. The governing area is the law of evidence: expert testimony and the permissible bases of an expert's opinion under FRE 702 and 703.

**Step 2 — Rule**

- FRE 702 permits a qualified expert to testify in the form of an opinion if her specialized knowledge will help the trier of fact, the testimony rests on sufficient facts or data, and it is the product of reliable methods reliably applied.
- FRE 703 allows an expert to base an opinion on facts or data she has personally observed or has been made aware of at or before the hearing. If experts in the field reasonably rely on such facts, they need not be admissible in evidence.
- Because an expert may rely on facts made known to her at the hearing, she may sit in the courtroom and hear the testimony. This is an exception to the sequestration rule (FRE 615).
- The expert may testify to the opinion without first identifying the underlying data, unless the court requires it (FRE 705). Disclosure on direct is therefore not a prerequisite.
- FRE 704(a) provides that an opinion is not objectionable merely because it embraces an ultimate issue. The exception is an opinion on a criminal defendant's mental state, which is not at issue here.
- The traditional route for using trial testimony as a basis is a hypothetical question, but an expert who heard the evidence may give an opinion directly.

**Step 3 — Application**

- The physician is presumably qualified, and the permanence of an injury is a medical matter that helps the jury.
- She heard all the evidence about the plaintiff's symptoms and conditions. Under Rule 703, this is a proper basis because the facts were made known to her at the hearing.
- Her lack of personal knowledge does not matter. Personal knowledge is required of lay witnesses (Rule 602) but not of experts.
- Permanence is a factual issue the jury will decide, but an expert opinion on it is not barred by the ultimate-issue rule, which Rule 704 has abolished.
- Option A is wrong because she need not identify the data first. Rule 705 allows the opinion without prior disclosure, though the court may require it.

**Step 4 — Conclusion**

- **A** is incorrect. Prior identification of the data is not required under Rule 705.
- **B** is correct. Rule 703 allows an expert to base her opinion on facts made known to her at the trial.
- **C** is incorrect. Experts do not need personal knowledge.
- **D** is incorrect. Experts may offer opinions on ultimate issues under Rule 704.

Final Answer Option: B
```
