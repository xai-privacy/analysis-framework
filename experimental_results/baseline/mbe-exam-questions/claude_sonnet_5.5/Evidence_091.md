# Question Evidence_091

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant is on trial for the brutal murder of a victim. The defendant's first witness testified that, in her opinion, the defendant is a peaceful and nonviolent person. The prosecution does not cross-examine the witness, who is then excused from further attendance. Which one of the following is INADMISSIBLE during the prosecution's rebuttal?\n\nOptions:\nA. Testimony by the witness's former employer that the witness submitted a series of false expense vouchers two years ago.\nB. Testimony by a police officer that the defendant has a long-standing reputation in the community as having a violent temper.\nC. Testimony by a neighbor that the witness has a long-standing reputation in the community as an untruthful person.\nD. Testimony by the defendant's former cell mate that he overheard the witness offer to provide favorable testimony if the defendant would pay her $5,000.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The question asks which item is inadmissible on rebuttal after the defendant's character witness gave opinion testimony that the defendant is peaceful.

**Option A:** The former employer would testify that the witness submitted false expense vouchers. This is extrinsic evidence of a specific instance of conduct offered to show the witness's untruthfulness. Under FRE 608(b), specific instances may be inquired into on cross-examination, but extrinsic evidence is not admissible to prove them. Nothing here is a conviction, so Rule 609 does not apply. The testimony would be inadmissible unless some other theory made it admissible, and none appears.

**Option B:** The police officer would testify to the defendant's reputation for a violent temper. Once the defendant puts his character in issue, the prosecution may rebut with reputation or opinion testimony under Rule 405(a). This is admissible.

**Option C:** The neighbor would testify to the witness's reputation for untruthfulness. Rule 608(a) allows reputation evidence to attack a witness's credibility. This is admissible, and it is not necessary that the witness was cross-examined.

**Option D:** The former cellmate would testify that the witness offered to give favorable testimony for $5,000. This shows bias or corruption, which is always admissible and may be proved by extrinsic evidence. Foundation requirements might be argued, since the witness has been excused and was not confronted. Under the federal rules, however, the court has discretion on that point, and the evidence is generally admissible.

**Conclusion:** Option A is the inadmissible item, because it is extrinsic evidence of a specific instance of conduct offered to attack character for truthfulness.

Final Answer Option: A
```
