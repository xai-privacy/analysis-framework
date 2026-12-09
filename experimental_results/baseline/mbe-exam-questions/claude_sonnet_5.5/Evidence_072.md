# Question Evidence_072

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nIn a contract suit by the plaintiff against the defendant, each of the following is an accepted method of authenticating the defendant's signature on a document offered by the plaintiff EXCEPT:\n\nOptions:\nA. A non-expert who, in preparation for trial, has familiarized himself with the defendant's usual signature testifies that, in his opinion, the questioned signature is genuine.\nB. The jury, without the assistance of an expert, compares the questioned signature with an admittedly authentic sample of the defendant's handwriting.\nC. A witness offers proof that the signature is on a document that has been in existence for at least 20 years, that was in a place where it would be if it was authentic, and that has no suspicious circumstances surrounding it.\nD. A witness testifies that the defendant admitted that the signature is his.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The question asks which method is NOT an accepted way to authenticate a signature. Under FRE 901(b)(2), a non-expert may give an opinion on genuineness of handwriting based on familiarity, but that familiarity must not have been acquired for purposes of the litigation.

Option A: The witness familiarized himself in preparation for trial. This is expressly disallowed, so it is not an accepted method.

Option B: Under 901(b)(3), the trier of fact may compare the questioned specimen with an authenticated specimen. This is accepted.

Option C: Under 901(b)(8), the ancient documents rule (20 years, in a place of natural custody, with no suspicious circumstances) is accepted.

Option D: An admission by the defendant that the signature is his is a party admission and is an accepted way to authenticate it.

The exception is A.

Final Answer Option: A
```
