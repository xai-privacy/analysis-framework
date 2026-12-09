# Question Evidence_206

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nWhen a man entered a bank and presented a check for payment, the bank teller recognized the signature on the check as a forgery because the check was drawn on the account of a customer whose handwriting she knew. The bank teller called the police. Before the police arrived, the man picked up the check from the counter and left. The man was charged with attempting to cash a forged check. At trial, the prosecutor called the bank teller to testify that the signature on the check was forged. Is the bank teller's testimony admissible?\n\nOptions:\nA. Yes, because a bank teller is by occupation an expert on handwriting.\nB. Yes, because it is rationally based on the bank teller's perception and is helpful to the jury.\nC. No, because the bank teller was at fault in allowing loss of the original by failing to secure the check.\nD. No, because it is not possible for either the jury or an expert to compare the signature on the missing check with a signature established as genuine.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This question tests lay opinion testimony under FRE 701 and the rules on authenticating handwriting under FRE 901(b)(2).

Under FRE 901(b)(2), a lay witness may give a nonexpert opinion on handwriting if it is based on familiarity that was not acquired for the litigation. The teller knew the customer's handwriting from her work, so she is familiar with it. Her opinion that the signature was forged rests on her own perception and familiarity, and it helps the jury decide whether the check was forged. That makes it admissible lay opinion under FRE 701.

Option A is wrong because a bank teller is not by occupation a handwriting expert. Her testimony comes in as lay opinion, not expert opinion.

Option C is wrong because any fault of the teller in letting the check go missing does not bar her testimony. The best evidence rule also would not exclude it. The rule applies when proving the content of a writing, and here the check's loss was caused by the defendant, who took it. Even if the rule applied, the original's unavailability through the defendant's act would excuse its absence. The testimony is also arguably about the forgery, not the check's contents.

Option D is wrong because a comparison with a genuine signature is not required when a witness is familiar with the handwriting.

Option B correctly states the basis for admissibility.

Final Answer Option: B
```
