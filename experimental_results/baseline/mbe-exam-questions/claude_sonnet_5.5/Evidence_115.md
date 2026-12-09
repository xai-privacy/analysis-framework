# Question Evidence_115

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nIn an automobile negligence action by a plaintiff against a defendant, a bystander testified for the plaintiff. The defendant later called a witness, who testified that the bystander's reputation for truthfulness was bad. On cross-examination of the witness, the plaintiff's counsel asks, \"Isn't it a fact that when you bought your new car last year, you made a false affidavit to escape paying the sales tax?\" This question is\n\nOptions:\nA. proper, because it will indicate the witness's standard of judgment as to reputation for truthfulness.\nB. proper, because it bears on the witness's credibility.\nC. improper, because character cannot be proved by specific instances of conduct.\nD. improper, because one cannot impeach an impeaching witness.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic MBE question. Under FRE 608(b), specific instances of conduct probative of truthfulness may be inquired into on cross-examination of a witness. A false affidavit made to avoid sales tax is an act of dishonesty, so it bears on the witness's character for truthfulness. The witness is a character witness who testified about the bystander's reputation, but that witness is still a witness whose own credibility may be attacked.

Option A is the historical rationale. Asking about specific acts tests the basis of the witness's knowledge of reputation, but that rationale applies to a witness's knowledge of the person's reputation, such as "have you heard" questions about the person being testified about. Here the question concerns the witness's own conduct, not the bystander's, so A does not fit.

Option B is correct: the question is proper under 608(b) because the false affidavit is probative of the witness's own untruthfulness, which bears on his credibility.

Option C is wrong because 608(b) allows inquiry into specific instances on cross-examination, and the rule against proving character by specific acts does not apply here.

Option D is wrong because an impeaching witness can be impeached like any other witness.

Final Answer Option: B
```
