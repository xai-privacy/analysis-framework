# Question Evidence_120

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for libel. After the plaintiff testified that the defendant wrote to the plaintiff's employer that the plaintiff was a thief, the defendant offers evidence that the plaintiff once stole money from a former employer. The evidence of the plaintiff's prior theft is\n\nOptions:\nA. admissible, as substantive evidence to prove that the plaintiff is a thief.\nB. admissible, but only to impeach the plaintiff's credibility.\nC. inadmissible, because character may not be shown by specific instances of conduct.\nD. inadmissible, because such evidence is more unfairly prejudicial than probative.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a libel case in which the defendant's defense is truth, so the plaintiff's character for honesty (being a thief) is an essential element of the defense. Under FRE 405(b), when character is an essential element of a charge, claim, or defense, it may be proved by specific instances of conduct. Truth is a defense to libel, and the statement was that the plaintiff is a thief. Thus the plaintiff's character trait is directly at issue.

Option A: Admissible as substantive evidence to prove the plaintiff is a thief. This fits, since character is an essential element of the truth defense and specific instances are allowed under 405(b).

Option B: Impeachment only. Theft is not necessarily a conviction, and under 608(b) a specific instance probative of untruthfulness could come in on cross-examination, but this question concerns substantive use, so B is too limited.

Option C is wrong because 405(b) allows specific instances when character is an essential element.

Option D is wrong because there is no basis for exclusion under Rule 403 that would override this.

Some might argue the defendant would need to plead truth, but the question implies the evidence is offered for that purpose. The answer is A.

Final Answer Option: A
```
