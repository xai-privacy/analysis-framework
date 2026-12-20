# Question Evidence_206

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
When a man entered a bank and presented a check for payment, the bank teller recognized the signature on the check as a forgery because the check was drawn on the account of a customer whose handwriting she knew. The bank teller called the police. Before the police arrived, the man picked up the check from the counter and left. The man was charged with attempting to cash a forged check. At trial, the prosecutor called the bank teller to testify that the signature on the check was forged. Is the bank teller's testimony admissible?

Options:
A. Yes, because a bank teller is by occupation an expert on handwriting.
B. Yes, because it is rationally based on the bank teller's perception and is helpful to the jury.
C. No, because the bank teller was at fault in allowing loss of the original by failing to secure the check.
D. No, because it is not possible for either the jury or an expert to compare the signature on the missing check with a signature established as genuine.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We need to analyze the question: The man presented a check for payment, teller recognized signature as forgery based on knowledge of customer's handwriting. She called police, but man took check and left. Charged with attempting to cash forged check. Prosecutor calls teller to testify that signature was forged. Is her testimony admissible?

Options: A: Yes, because bank teller is by occupation an expert on handwriting. That's not generally true; tellers are not automatically experts. So likely not.

B: Yes, because it is rationally based on the bank teller's perception and is helpful to the jury. This sounds like lay opinion testimony under Federal Rule 701. Lay opinion is admissible if (a) rationally based on the witness's perception, (b) helpful to clearly understanding the witness's testimony or determining a fact in issue, and (c) not based on scientific, technical, or other specialized knowledge. Here, the teller personally knew the customer's handwriting and recognized the forgery. That is a lay opinion based on familiarity. So B seems correct.

C: No, because the bank teller was at fault in allowing loss of the original by failing to secure the check. That might be a best evidence rule issue? But the original is lost, but the testimony is about the signature. The best evidence rule applies to proving the content of a writing. However, the witness can testify from memory if the original is unavailable and not due to her fault? But here, she didn't lose it; the man took it. She called police, but he picked it up. She might have been negligent? But the question says "before the police arrived, the man picked up the check from the counter and left." So she didn't secure it. But is that fault? Possibly, but the best evidence rule might not bar testimony if the original is lost or destroyed, unless the proponent lost it in bad faith. Here, the prosecutor is offering the testimony, not the teller. The teller is a witness. The rule is that if the original is lost, secondary evidence is admissible if the loss is not due to the proponent's bad faith. The proponent is the prosecution. The teller is not the proponent. So likely not a bar. Also, the testimony is about the signature being forged, which is an opinion, not the content of the check. The check itself is a writing, but the testimony is about the signature's authenticity. The best evidence rule might apply if trying to prove the terms of the check, but here it's about the signature. However, the signature is part of the writing. But there is an exception for lay opinion about handwriting based on familiarity. So C is likely incorrect.

D: No, because it is not possible for either the jury or an expert to compare the signature on the missing check with a signature established as genuine. That is not true; the teller can testify from memory. The jury can hear her opinion. They don't need the original for comparison if she has personal knowledge. So D is wrong.

Thus B is correct. But we need to ensure that the testimony is rationally based on perception: she saw the check and recognized the signature as not matching the customer's handwriting. That is perception. Helpful to jury because they don't have the check. So B.

Final answer: B.</think>The bank teller's testimony is admissible as lay opinion evidence under Federal Rule of Evidence 701. The teller personally knew the customer's handwriting and recognized the signature as a forgery based on her perception. This opinion is rationally derived from her firsthand observation and is helpful to the jury in determining whether the man attempted to cash a forged check. The other options are incorrect: bank tellers are not automatically experts (A); the loss of the check does not bar testimony under the best evidence rule, as the teller is not the proponent and there is no bad faith (C); and the jury can rely on the teller's familiarity with the genuine signature without needing the original for comparison (D).

Final Answer Option: B
```
