# Question Evidence_118

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nIn a federal court diversity action by a plaintiff against a defendant on an insurance claim, a question arose whether the court should apply a presumption that, where both husband and wife were killed in a common accident, the husband died last. Whether this presumption should be applied is to be determined according to\n\nOptions:\nA. traditional common law.\nB. federal statutory law.\nC. the law of the state whose substantive law is applied.\nD. the federal common law.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
In a federal diversity action on an insurance claim, which source of law decides whether to apply a presumption about survivorship, namely that the husband died last when both spouses die in a common accident? The governing area is Evidence and Civil Procedure (Erie doctrine), specifically Federal Rule of Evidence 302.

**Step 2 — Rule**
- Under Erie, a federal court sitting in diversity applies state substantive law.
- FRE 302 provides that in a civil case, state law governs the effect of a presumption respecting a fact that is an element of a claim or defense as to which state law supplies the rule of decision.
- Exceptions: federal law governs presumptions in federal-question cases, and FRE 301 supplies the default effect of presumptions only where federal law governs. There is no federal statute or rule on survivorship presumptions that would displace state law here.

**Step 3 — Application**
- The case is a diversity action on an insurance claim, so state law supplies the rule of decision.
- The survivorship presumption bears on an element of the claim: who died last determines who is entitled to the proceeds.
- Because that fact is an element of a claim governed by state law, FRE 302 requires that state law determine the presumption's application and effect.
- No federal statute governs, and no federal common law applies in this diversity context, because Erie bars general federal common law on matters governed by state substantive law.
- "Traditional common law" is not a controlling source in a federal diversity case.

**Step 4 — Conclusion**
The correct answer is C, because FRE 302 makes the law of the state whose substantive law applies control the presumption.
- A fails because general common law was rejected by Erie.
- B fails because no federal statute governs survivorship presumptions. FRE 302 itself points to state law.
- D fails because Erie forecloses federal common law on matters of state substantive law, and the presumption concerns an element of a state-law claim.

Final Answer Option: C
```
