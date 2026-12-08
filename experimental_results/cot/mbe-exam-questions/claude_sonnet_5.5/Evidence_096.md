# Question Evidence_096

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA corporation sued a defendant for ten fuel oil deliveries not paid for. The defendant denied that the deliveries were made. At trial, the corporation calls its office manager to testify that the corporation's employees always record each delivery in duplicate, give one copy to the customer, and place the other copy in the corporation's files; that he (the office manager) is the custodian of those files; and that his examination of the files before coming to court revealed that the ten deliveries were made. The office manager's testimony that the invoices show ten deliveries is\n\nOptions:\nA. admissible, because it is based on regularly kept business records.\nB. admissible, because the office manager has first-hand knowledge of the contents of the records.\nC. inadmissible, because the records must be produced in order to prove their contents.\nD. inadmissible, because the records are self-serving.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether a records custodian may testify orally to the contents of the corporation's delivery invoices, without producing the invoices, to prove that ten deliveries were made. The governing area is evidence, specifically the best evidence rule (the rule on proving the content of writings), along with hearsay and the business records exception.

**Step 2 – Rule**
- **Best evidence rule (FRE 1002):** To prove the content of a writing, the original (or an admissible duplicate) is required. Secondary evidence, including oral testimony about the contents, is allowed only if the original is shown to be lost or destroyed without bad faith, unobtainable, in the opponent's possession after notice, or collateral (FRE 1004). Voluminous records may be summarized under FRE 1006, but only if the originals are made available for examination.
- **Business records exception (FRE 803(6)):** Regularly kept records made at or near the time by someone with knowledge, in the course of regular business activity, and authenticated by a custodian or other qualified witness, are exempt from the hearsay rule. This overcomes hearsay only. It does not excuse compliance with the best evidence rule.
- **"Self-serving" is not a ground for exclusion.** Business records are routinely offered by the party that created them.

**Step 3 – Application**
- The corporation is trying to prove the contents of the invoices, namely that ten deliveries were recorded.
- The office manager has no personal knowledge of the deliveries. He knows only what the files say.
- No originals or duplicates were offered. No foundation was laid that the records are lost, destroyed, or unobtainable, and no FRE 1006 summary was offered with the records made available.
- The records themselves might satisfy the business records exception if offered. But the testimony describing what they contain is secondary evidence of their content, and the best evidence rule bars it.
- The "self-serving" objection has no basis as a rule of exclusion.

**Step 4 – Conclusion**
The testimony is inadmissible because the records themselves must be produced to prove their contents, which makes **C** correct.
- **A** is wrong. The business records exception answers the hearsay problem, not the best evidence problem. The records would have to be introduced, not merely described.
- **B** is wrong. Having read the files gives the manager knowledge of the writings' contents, not of the deliveries. Even so, oral testimony about the contents of writings is barred by the best evidence rule.
- **D** is wrong. Being self-serving is not a basis for excluding evidence, and business records are admissible even when offered by the party that made them.

Final Answer Option: C
```
