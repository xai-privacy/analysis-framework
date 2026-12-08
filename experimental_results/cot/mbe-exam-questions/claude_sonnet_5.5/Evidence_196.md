# Question Evidence_196

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant's house was destroyed by fire and she was charged with arson. To prove that the defendant had a motive to burn down her house, the government offered evidence that the defendant had fully insured the house and its contents. Should the court admit this evidence?\n\nOptions:\nA. No, because the probative value of the evidence of insurance upon the issue of whether the defendant intentionally burned her house down is substantially outweighed by the dangers of unfair prejudice and confusion of the jury.\nB. No, because evidence of insurance is not admissible upon the issue of whether the insured acted wrongfully.\nC. Yes, because evidence of insurance on the house has a tendency to show that the defendant had a motive to burn down the house.\nD. Yes, because any conduct of a party to the case is admissible when offered against the party.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether evidence that the defendant fully insured the house and its contents is admissible in an arson prosecution to show she had a motive to burn the house down. This is a question of relevance and of the limits on excluding relevant evidence under the Federal Rules of Evidence (FRE 401–403 and 411).

**Step 2 — Rule**
- FRE 401: Evidence is relevant if it has any tendency to make a fact of consequence more or less probable.
- FRE 402: Relevant evidence is admissible unless some rule excludes it.
- FRE 403: The court may exclude relevant evidence only if its probative value is *substantially outweighed* by unfair prejudice, confusion, and similar dangers.
- FRE 411: Evidence that a person was or was not insured against liability is not admissible to prove whether the person acted negligently or wrongfully. The court may admit it for another purpose, such as proving ownership, control, or bias. Rule 411 covers only *liability* insurance.
- Motive is a permissible, relevant purpose, and it is not barred by Rule 404(b).
- There is no general rule that all of a party's conduct is admissible against that party. The party-opponent rule, FRE 801(d)(2), applies to *statements*, and it is still subject to the relevance rules.

**Step 3 — Application**
- Relevance: A financial gain from the fire gives the defendant a reason to burn the house. Full insurance makes it more probable that she set the fire, so the evidence is relevant to motive.
- Rule 411: The insurance here is *property (fire) insurance* on her own house, not liability insurance. It is also offered to show motive, not to show negligence or wrongful conduct. Rule 411 therefore does not apply, and even if it did, motive is a permitted "other purpose."
- Rule 403: The evidence has substantial probative value because motive is central in an arson case. Insurance coverage is not inflammatory. Nothing suggests unfair prejudice or jury confusion that would *substantially outweigh* that value.
- Party conduct: The evidence is admissible because it is relevant, not because every act of a party is admissible against that party.

**Step 4 — Conclusion**
- A fails because the probative value is high and the risk of unfair prejudice is slight, so Rule 403 does not require exclusion.
- B fails because Rule 411 bars only liability insurance offered to prove negligence or wrongdoing, and this is property insurance offered to show motive.
- C is correct because the insurance is relevant to motive and no rule excludes it.
- D fails because it overstates the law. Admissibility depends on relevance and the absence of an exclusionary rule, not on the evidence being a party's conduct.

Final Answer Option: C
```
