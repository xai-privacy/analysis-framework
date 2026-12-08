# Question Evidence_206

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nWhen a man entered a bank and presented a check for payment, the bank teller recognized the signature on the check as a forgery because the check was drawn on the account of a customer whose handwriting she knew. The bank teller called the police. Before the police arrived, the man picked up the check from the counter and left. The man was charged with attempting to cash a forged check. At trial, the prosecutor called the bank teller to testify that the signature on the check was forged. Is the bank teller's testimony admissible?\n\nOptions:\nA. Yes, because a bank teller is by occupation an expert on handwriting.\nB. Yes, because it is rationally based on the bank teller's perception and is helpful to the jury.\nC. No, because the bank teller was at fault in allowing loss of the original by failing to secure the check.\nD. No, because it is not possible for either the jury or an expert to compare the signature on the missing check with a signature established as genuine.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether a lay witness, a bank teller familiar with the customer's handwriting, may testify that the signature on a check was forged, when the original check is no longer available. This is an Evidence issue involving lay opinion testimony and handwriting identification (FRE 701, 901(b)(2)), with a secondary best-evidence question.

**Step 2 – Rule**
- Under FRE 701, a lay witness may give an opinion that is (a) rationally based on the witness's perception, (b) helpful to understanding the testimony or determining a fact in issue, and (c) not based on scientific, technical, or specialized knowledge.
- Under FRE 901(b)(2), a lay witness may give a nonexpert opinion on whether handwriting is genuine, if it rests on familiarity that was not acquired for the litigation. The same principle supports testimony that a signature is not genuine.
- Under FRE 1002 and 1004, secondary evidence of a writing's contents is admissible if the original is lost or destroyed, unless the proponent lost or destroyed it in bad faith. Here the defendant took the original.
- Expertise (FRE 702) is not needed for lay familiarity testimony, and comparison with a known genuine exemplar is not required for it.

**Step 3 – Application**
- The teller knew the customer's handwriting from her work, not from preparing for litigation. Her opinion is therefore rationally based on her own perception and familiarity.
- It helps the jury because the check is unavailable and the jury cannot compare signatures itself.
- She is testifying as a lay witness, not as a handwriting expert. Her occupation does not make her an expert on handwriting.
- The original is missing because the defendant took it, not because of any bad faith by the prosecution. Any fault by the teller in failing to secure the check is irrelevant to admissibility. The testimony concerns forgery, and secondary evidence would be allowed in any event.
- No comparison with a known genuine signature is required for lay-familiarity identification.

**Step 4 – Conclusion**
- **A** is wrong because a bank teller is not an expert on handwriting by occupation. The testimony is admissible as lay opinion, not expert opinion.
- **B** is correct because the testimony satisfies FRE 701 and 901(b)(2).
- **C** is wrong because the teller's fault is not a ground for exclusion, and the defendant caused the loss of the original.
- **D** is wrong because lay-familiarity testimony does not depend on a comparison of signatures by the jury or an expert.

Final Answer Option: B
```
