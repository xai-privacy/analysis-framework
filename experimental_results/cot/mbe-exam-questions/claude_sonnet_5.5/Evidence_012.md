# Question Evidence_012

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nThe prosecution, in its case in chief, offers evidence that when the defendant was arrested one day after the crime, he had a quantity of heroin and a hypodermic needle in his possession. This evidence should be\n\nOptions:\nA. admitted to prove the defendant's motive to commit the crime.\nB. admitted to prove the defendant's propensity to commit crimes.\nC. excluded, because its probative value is substantially outweighed by the danger of unfair prejudice.\nD. excluded, because such evidence may be offered only to rebut evidence of good character offered by the defendant.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether the prosecution may use, in its case in chief, evidence that the defendant possessed heroin and a hypodermic needle when arrested one day after the crime. This is an evidence question about relevance, character and other-acts evidence under FRE 401–404, and balancing under FRE 403.

**Step 2 – Rule**
- Evidence is relevant if it makes a fact of consequence more or less probable (FRE 401). Relevant evidence is generally admissible.
- Evidence of other crimes, wrongs, or acts is not admissible to show bad character or propensity to act in conformity (FRE 404(b)). It may be admitted for a non-propensity purpose such as motive, intent, identity, or plan, but only if that purpose is genuinely at issue and the evidence logically supports it.
- Even relevant evidence may be excluded if its probative value is substantially outweighed by the danger of unfair prejudice, confusion, or similar dangers (FRE 403).
- The prosecution may attack the defendant's character only to rebut character evidence the defendant has first offered (FRE 404(a)(2)(A)). That rebuttal rule is not the only route to admission, because 404(b) permits other purposes.

**Step 3 – Application**
- Propensity (B): The evidence shows the defendant uses or possesses drugs. Using it to suggest he is a criminal type who likely committed the crime is the forbidden propensity inference, so B fails.
- Motive (A): Drug possession can show motive in some cases, for example when a heroin habit supplies a need for money. Here there is no showing that the crime was one connected to financing a habit, and no evidence of addiction beyond possession a day later. The link to motive is speculative, so the probative value is slight.
- Prejudice (C): Evidence of heroin and a needle strongly invites the jury to view the defendant as a "drug addict" and a bad person. That danger of unfair prejudice substantially outweighs the minimal probative value.
- Rebuttal-only rule (D): This misstates the law. Character evidence is not the only route to admission, because evidence may be offered for non-character purposes under 404(b). The evidence fails on the 403 balance, not because of a rebuttal-only rule.

**Step 4 – Conclusion**
The evidence has weak, speculative relevance and carries a high risk of unfair prejudice, so it should be excluded under Rule 403. Option A fails because no foundation links the drugs to motive. Option B fails because propensity is an impermissible purpose. Option D fails because it misstates the rule: the prosecution is not limited to using such evidence in rebuttal of defendant's character evidence.

Final Answer Option: C
```
