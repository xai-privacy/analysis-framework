# Question Evidence_140

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant is charged with aggravated assault on a game warden. The defendant testified that, when he was confronted by the warden, who was armed and out of uniform, the defendant believed the warden was a robber and shot in self-defense. The state calls a witness to testify that a year earlier, he had seen the defendant shoot a man without provocation and thereafter falsely claimed self-defense. The witness's testimony is\n\nOptions:\nA. admissible, as evidence of the defendant's untruthfulness.\nB. admissible, as evidence that the defendant did not act in self-defense on this occasion.\nC. inadmissible, because it is improper character evidence.\nD. inadmissible, because it is irrelevant to the defense the defendant raised.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether the prosecution may call a witness to testify that the defendant, a year earlier, shot another man without provocation and then falsely claimed self-defense. The defendant is now claiming self-defense. The governing area is the law of evidence: character evidence, other-acts evidence, and impeachment by specific instances of conduct (FRE 404, 608(b)).

**Step 2 – Rule**
- Evidence of other crimes, wrongs, or acts is not admissible to prove a person's character in order to show action in conformity with it (FRE 404(b)). It may be admitted for a non-propensity purpose such as motive, intent, absence of mistake, identity, or common plan. That purpose must be genuinely independent of propensity, and the evidence is still subject to Rule 403.
- The prosecution cannot attack the defendant's character with specific bad acts as substantive proof of guilt. Character evidence offered by the prosecution is allowed only to rebut character evidence the defendant has first put in issue, and then only as reputation or opinion.
- Under FRE 608(b), specific instances of conduct bearing on truthfulness may be explored on cross-examination of the witness. They may not be proved by extrinsic evidence, such as another witness's testimony.

**Step 3 – Application**
- The prior shooting is offered to show that the defendant is the sort of person who shoots people without cause and lies about it. The inference is that he probably did not act in self-defense this time. That is a pure propensity inference, and 404(b) forbids it.
- No genuine non-character theory fits. The incident is a single event a year earlier. It is not a signature crime, and it is too isolated to support a "doctrine of chances" argument that the claim of mistake is implausible. The defendant has not put his character in issue.
- As to untruthfulness, the prior false claim of self-defense does bear on credibility. But 608(b) allows it to be raised only on cross-examination of the defendant. The state cannot call an extrinsic witness to prove it, so Option A fails.
- The evidence is not irrelevant. Its relevance rests on a forbidden propensity inference, not on a lack of logical connection to self-defense, so Option D mislabels the problem.

**Step 4 – Conclusion**
The testimony is inadmissible because it is improper character evidence offered to show conformity.
- **A** is wrong because 608(b) bars extrinsic proof of specific instances of untruthfulness.
- **B** is wrong because that is exactly the forbidden propensity use under 404(b).
- **D** is wrong because the evidence is logically relevant to the defense, but only through a prohibited inference.
- **C** is correct.

Final Answer Option: C
```
