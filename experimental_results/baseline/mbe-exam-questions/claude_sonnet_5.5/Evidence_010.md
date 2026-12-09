# Question Evidence_010

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant on a product liability claim. A friend testified for the plaintiff. On cross-examination, which of the following questions is the trial judge most likely to rule improper?\n\nOptions:\nA. \"Isn't it a fact that you are the plaintiff's close friend?\"\nB. \"Isn't it true that you are known in the community as 'Lush' because of your addiction to alcohol?\"\nC. \"Didn't you fail to report some income on your tax return last year?\"\nD. \"Weren't you convicted, seven years ago in this court, of obtaining money under false pretenses?\"\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a recurring MBE question about the scope of impeachment on cross-examination.

**Option A:** Bias is always a proper subject of impeachment, and a close friendship with the plaintiff shows possible bias. The question is proper.

**Option B:** Being known as "Lush" because of alcohol addiction is not a prior conviction and is not an act probative of truthfulness. It is not proper character impeachment. Addiction could bear on capacity to perceive only if the witness was impaired at the time of the events. Even then, the question as asked, about community reputation and nickname, does not address that. Reputation for alcoholism says nothing about truthfulness, so the question is likely improper.

**Option C:** Failing to report income on a tax return is a specific act probative of untruthfulness, since it involves deceit. Under FRE 608(b), it may be asked about on cross-examination in the court's discretion. The question is proper.

**Option D:** A conviction for obtaining money under false pretenses is a crimen falsi offense. Under FRE 609(a)(2), it is admissible regardless of punishment. It is seven years old, which is within the 10-year limit. The question is proper.

The most likely improper question is B.

Final Answer Option: B
```
