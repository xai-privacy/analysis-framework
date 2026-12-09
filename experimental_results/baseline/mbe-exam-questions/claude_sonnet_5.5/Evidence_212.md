# Question Evidence_212

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant was charged with the crime of defrauding the federal agency where he worked as an accountant. At trial, the court allowed the defendant to call his supervisor at the large corporation where he had previously worked, who testified about the defendant's good reputation in the community for honesty. Over objection, the defendant then sought to elicit testimony from his former supervisor that on several occasions the corporation had, without incident, entrusted him with large sums of money. Should the testimony be admitted?\n\nOptions:\nA. No, because the testimony is extrinsic evidence on a collateral matter.\nB. No, because good character cannot be proved by specific instances of conduct unless character is an essential element of the charge or defense.\nC. Yes, because it is evidence of a pertinent character trait offered by an accused.\nD. Yes, because it is relevant to whether the defendant was likely to have taken money as charged in this case.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The question is whether a defendant who has offered reputation testimony about his honesty may also prove that trait through specific instances of conduct.

Under FRE 404(a)(2)(A), an accused may offer evidence of a pertinent character trait, and honesty is pertinent to a fraud charge. Under FRE 405(a), though, character may be proved by reputation or opinion testimony. Specific instances of conduct are allowed on direct examination only when character is an essential element of a charge, claim, or defense (FRE 405(b)). Here, character is not an essential element of fraud. Specific instances are otherwise permitted only on cross-examination of a character witness.

The testimony about being entrusted with large sums of money is a specific instance of conduct offered on direct to prove good character. It is therefore inadmissible under Rule 405.

Option A is not the best choice. The matter is not really "collateral" in the sense of impeachment, so the problem is not the extrinsic-evidence rule but the method of proving character. Option C is wrong because, although the trait is pertinent, the method of proof is improper. Option D is wrong because it relies on propensity reasoning and ignores Rule 405's limits on the form of proof. Option B correctly states the rule.

Final Answer Option: B
```
