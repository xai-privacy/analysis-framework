# Question Evidence_214

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant was charged with possession of marijuana with intent to distribute. On direct examination, the defendant testified that he worked with disadvantaged children as a drug counselor, that he hated drugs, that he would \"never possess or distribute drugs,\" and that he had never used drugs and would not touch them. The government offered as a rebuttal witness a police officer who would testify that, three years earlier, he saw the defendant buy cocaine from a street dealer. The defendant objected. Is the testimony of the police officer about the prior drug transaction admissible to impeach the defendant?\n\nOptions:\nA. No, because the bad act of buying drugs is not sufficiently probative of a witness's character for truthfulness.\nB. No, because it is contradiction on a collateral matter.\nC. Yes, because it is proper contradiction.\nD. Yes, because the bad act shows a disregard for the law and makes it less likely that the defendant would respect the oath of truthfulness.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This question tests impeachment by contradiction and the collateral matter rule.

The defendant's direct testimony went beyond a denial of the charged conduct. He said he had never used drugs and would never possess them. The question is whether extrinsic evidence of a prior drug purchase can be used to contradict that.

Option A is a true statement about FRE 608(b), since buying drugs is not probative of truthfulness. But 608(b) also bars extrinsic evidence of such acts, and contradiction is a separate doctrine, so A is not the proper basis for the ruling.

Option D is wrong. A disregard for the law is not the test for character for truthfulness under 608(b), and extrinsic evidence is barred under that rule anyway.

The choice is between B and C. Under the collateral matter rule, extrinsic evidence may be used to contradict a witness only on non-collateral matters. A matter is non-collateral if it is relevant independently of the contradiction, for example if it is an element of the case or is admissible under 404(b).

The defendant is charged with possession of marijuana with intent to distribute. His testimony that he has never possessed or used drugs and would never do so is a broad claim that goes to the heart of the case. He volunteered it on direct examination, and it is not a stray detail. Many courts, including under the "opening the door" doctrine in cases like Walder v. United States, allow contradiction of sweeping direct-examination claims like this. But the prior act involved cocaine, and the charge is marijuana. A prior purchase of cocaine does bear on his claim that he has never used or possessed drugs, and so on his claim of lack of knowledge or intent.

The question is built around a collateral-matter issue, and the answer turns on whether the testimony was elicited on direct and relates to the charged offense. In the typical bar-exam version, a defendant who makes sweeping claims on direct opens the door, and the contradiction is permitted. Walder and Havens involved this kind of volunteered, sweeping denial. The statement "I would never possess drugs" is directly relevant to the charge, so it is not collateral.

The best answer is C.

Final Answer Option: C
```
