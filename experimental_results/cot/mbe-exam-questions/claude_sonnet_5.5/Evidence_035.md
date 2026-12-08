# Question Evidence_035

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant for injuries the plaintiff received in an automobile accident. The plaintiff claims the defendant was negligent in (a) exceeding the posted speed limit of 35 m.p.h., (b) failing to keep a lookout, and (c) crossing the center line. A bystander, the plaintiff's eyewitness, testified on cross-examination that the defendant was wearing a green sweater at the time of the accident. The defendant's counsel calls another witness to testify that the defendant's sweater was blue. The defendant's witness' testimony is\n\nOptions:\nA. admissible as substantive evidence of a material fact.\nB. admissible as bearing on the bystander's truthfulness and veracity.\nC. inadmissible, because it has no bearing on the capacity of the bystander to observe.\nD. inadmissible, because it is extrinsic evidence of a collateral matter.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether a defense witness may contradict the bystander's cross-examination testimony about the color of the defendant's sweater. The sweater color has nothing to do with the negligence claims. The governing area is Evidence, specifically impeachment by contradiction and the collateral matter rule.

**Step 2 — Rule**

- Evidence is relevant if it tends to make a fact of consequence to the action more or less probable (FRE 401). Substantive evidence must go to a material fact.
- A witness may be impeached by contradiction, meaning other evidence shows the witness erred or lied about a point.
- Under the collateral matter rule, extrinsic evidence may not be used to contradict a witness on a collateral matter. A matter is collateral if it could not be shown independently of the contradiction, that is, if it is not relevant to a substantive issue and does not fall within a recognized impeachment category.
- Extrinsic evidence is allowed on non-collateral matters. These include bias, interest, or motive; prior convictions; sensory or mental capacity defects; and contradiction on material facts.
- Specific instances of conduct bearing on truthfulness (FRE 608(b)) can be asked about on cross-examination, but extrinsic evidence of them is barred.

**Step 3 — Application**

- The sweater color is not an element of or relevant to speeding, lookout, or crossing the center line. It is not a material fact, so Option A fails.
- The only purpose of the testimony is to show the bystander was mistaken about the sweater, which suggests a general lack of reliability. That is impeachment by contradiction on a detail that has no independent relevance to the case. Because the testimony has no independent relevance, it falls under the collateral matter rule.
- It does not show bias or a sensory defect. One could argue it bears on the bystander's powers of observation, but the point is trivial and not independently provable. The bystander was never shown to have been badly positioned or impaired, so the rule bars extrinsic proof.
- The bystander's truthfulness is not shown to be at issue, because a color mistake does not show lying. A prior inconsistent statement or a reputation-for-untruthfulness witness would be needed. Option B fails.
- Option C is partly correct that the testimony does not show a capacity defect. However, its reasoning is less precise than Option D's. The real basis for exclusion is the collateral matter rule. Also, a mistake about color could arguably bear on observation, so C's stated reason is weaker.
- Option D states the standard rule: extrinsic evidence of a collateral matter is inadmissible.

**Step 4 — Conclusion**

Option D is correct. The sweater color is collateral. It is not relevant to any issue in the case, and it is not a recognized category of impeachment such as bias, capacity, or conviction. Extrinsic contradiction evidence on it is therefore inadmissible.

- A fails because the sweater color is not a material fact.
- B fails because a color discrepancy does not show untruthfulness, and extrinsic proof of it is barred anyway.
- C reaches the right result but gives a less accurate reason than D.

Final Answer Option: D
```
