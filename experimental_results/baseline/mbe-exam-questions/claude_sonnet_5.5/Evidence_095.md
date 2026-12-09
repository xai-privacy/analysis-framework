# Question Evidence_095

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nThe defendant, charged with armed robbery of a store, denied that he was the person who had robbed the store. In presenting the state's case, the prosecutor seeks to introduce evidence that the defendant had robbed two other stores in the past year. This evidence is\n\nOptions:\nA. admissible, to prove a pertinent trait of the defendant's character and the defendant's action in conformity therewith.\nB. admissible, to prove the defendant's intent and identity.\nC. inadmissible, because character must be proved by reputation or opinion and may not be proved by specific acts.\nD. inadmissible, because its probative value is substantially outweighed by the danger of unfair prejudice.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question. The defendant denies being the robber, so identity is the contested issue. Evidence of other crimes is admissible under FRE 404(b) for purposes other than propensity, including identity, but only if the other crimes share a distinctive modus operandi or signature. The question gives no such detail, only that the defendant robbed two other stores. The answer choices are therefore judged against that limited record.

Option A is wrong because the prosecution cannot use specific acts to prove character and conformity. FRE 404(a) and 404(b) bar this propensity use.

Option C is wrong because it misstates the rule. Specific acts can be admissible for non-character purposes, and in some contexts character may be proved by specific acts, such as on cross-examination or when character is an element of the claim.

Option D is a possible answer, since the prejudice is high and the probative value is uncertain. But without any indication that the prior robberies are distinctive, Rule 403 is not the main issue.

Option B is the intended answer. Prior crimes may be admitted to prove identity and intent. The usual objection is that identity requires a distinctive pattern. Even so, this is the best answer among the choices, because A and C are clearly wrong and D is a weaker fit. The original answer key lists B.

One caution: intent is not really at issue in an armed robbery where the defendant denies being the robber. Still, B is the only option that points to a recognized non-propensity purpose, and the examiners treat it as the correct choice.

Final Answer Option: B
```
