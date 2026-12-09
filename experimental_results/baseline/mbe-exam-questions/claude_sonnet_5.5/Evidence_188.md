# Question Evidence_188

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant is on trial for attempted fraud. The state charges that the defendant switched a price tag from a cloth coat to a more expensive fur-trimmed coat and then presented the latter for purchase at the cash register. The defendant testified in her own behalf that the tag must have been switched by someone else. On cross-examination, the prosecutor asks whether the defendant was convicted on two prior occasions of misdemeanor fraud in the defrauding of a retailer by the same means of switching the price tag on a fur-trimmed coat. Is the question about the convictions for the earlier crimes proper?\n\nOptions:\nA. It is not proper either to impeach the defendant or to prove that the defendant committed the crime.\nB. It is proper both to prove that the defendant committed the crime and to impeach the defendant.\nC. It is proper to impeach the defendant, but not to prove that the defendant committed the crime.\nD. It is proper to prove the defendant committed the crime, but not to impeach the defendant.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
Two separate evidentiary rules apply: impeachment by prior conviction (FRE 609) and other-acts evidence offered to prove identity, plan, or absence of mistake (FRE 404(b)).

**Impeachment (Rule 609).** A misdemeanor conviction is admissible for impeachment only if it involved a dishonest act or false statement (a crimen falsi offense). Fraud is a crime of dishonesty, so under Rule 609(a)(2) the convictions are admissible to impeach the defendant, and the court has no discretion to exclude them. The convictions are not stated to be more than ten years old, so Rule 609(b) is not a problem. The question is therefore proper for impeachment.

**Proof of the crime (Rule 404(b)).** Evidence of prior crimes is inadmissible to show propensity. It may be admitted for another purpose, such as identity, modus operandi, intent, knowledge, or absence of mistake. Here the defendant claims someone else switched the tag, which puts identity and absence of mistake in issue. The prior crimes used the same distinctive method, switching a price tag on a fur-trimmed coat, so they are probative of identity through a signature method, and of knowledge and intent. The question is therefore also proper to prove that the defendant committed the crime, without relying on propensity.

Both purposes are permissible, so option B is correct.

Final Answer Option: B
```
