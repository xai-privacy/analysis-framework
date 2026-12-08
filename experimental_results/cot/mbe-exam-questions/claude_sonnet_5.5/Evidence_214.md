# Question Evidence_214

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant was charged with possession of marijuana with intent to distribute. On direct examination, the defendant testified that he worked with disadvantaged children as a drug counselor, that he hated drugs, that he would \"never possess or distribute drugs,\" and that he had never used drugs and would not touch them. The government offered as a rebuttal witness a police officer who would testify that, three years earlier, he saw the defendant buy cocaine from a street dealer. The defendant objected. Is the testimony of the police officer about the prior drug transaction admissible to impeach the defendant?\n\nOptions:\nA. No, because the bad act of buying drugs is not sufficiently probative of a witness's character for truthfulness.\nB. No, because it is contradiction on a collateral matter.\nC. Yes, because it is proper contradiction.\nD. Yes, because the bad act shows a disregard for the law and makes it less likely that the defendant would respect the oath of truthfulness.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether the government may impeach a testifying criminal defendant with extrinsic evidence, namely an officer's testimony about a three-year-old cocaine purchase. The defendant volunteered on direct that he never possessed or used drugs. The governing area is the Federal Rules of Evidence on impeachment, specifically impeachment by contradiction, the collateral-matter rule, and FRE 608(b).

**Step 2 – Rule**
- Impeachment by contradiction: a party may rebut a witness's testimony with evidence showing the testimony is untrue.
- Collateral-matter rule: extrinsic evidence may not be used to contradict a witness on a purely collateral matter, meaning one not independently relevant to the case.
- Exceptions to that limit:
  - The matter is independently relevant to a substantive issue in the case.
  - A defendant makes broad, sweeping claims on direct, opening the door. *Walder v. United States* and *United States v. Havens* allow the government to rebut such claims with otherwise inadmissible evidence.
- FRE 608(b): specific instances of conduct probative of untruthfulness may be inquired into on cross, but extrinsic evidence is barred. This rule governs attacks on character for truthfulness, not contradiction.
- FRE 403 still applies, but the defendant's own testimony supplies strong probative value.

**Step 3 – Application**
- The prosecution is not offering the cocaine purchase to show a character for untruthfulness, so 608(b) does not control. It is offered to contradict the defendant's specific testimony.
- The defendant's statements went beyond a denial of the charge. He volunteered that he would "never possess or distribute drugs" and had never used them.
- Those statements concern the very crime charged, possession with intent to distribute. They are not collateral, because they bear directly on a substantive issue and not just on credibility.
- The defendant opened the door with sweeping claims, so the government may rebut them with the officer's eyewitness account of a drug purchase. The cocaine purchase directly contradicts "never possess" and "never used or touched drugs."
- A different drug and a three-year gap do not defeat contradiction, because the claim was categorical ("never").

**Step 4 – Conclusion**
Option C is correct because the officer's testimony is proper contradiction of the defendant's own broad claims about the charged conduct.

- **A:** It is true that buying drugs is not especially probative of untruthfulness. But the evidence is admissible on a different theory, contradiction, so "No" is wrong.
- **B:** The matter is not collateral, because it relates directly to the charged offense and the defendant put it in issue with sweeping claims.
- **D:** This relies on the "disregard for the law" theory, which is not a proper basis for impeachment. Evidence of lawlessness generally is not probative of truthfulness under 608(b).

Final Answer Option: C
```
