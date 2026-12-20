# Question Evidence_072

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
In a contract suit by the plaintiff against the defendant, each of the following is an accepted method of authenticating the defendant's signature on a document offered by the plaintiff EXCEPT:

Options:
A. A non-expert who, in preparation for trial, has familiarized himself with the defendant's usual signature testifies that, in his opinion, the questioned signature is genuine.
B. The jury, without the assistance of an expert, compares the questioned signature with an admittedly authentic sample of the defendant's handwriting.
C. A witness offers proof that the signature is on a document that has been in existence for at least 20 years, that was in a place where it would be if it was authentic, and that has no suspicious circumstances surrounding it.
D. A witness testifies that the defendant admitted that the signature is his.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are asked: "In a contract suit by the plaintiff against the defendant, each of the following is an accepted method of authenticating the defendant's signature on a document offered by the plaintiff EXCEPT:" So we need to find which one is NOT an accepted method. Options A, B, C, D. We need to evaluate each under evidence law (likely Federal Rules of Evidence or common law, as MBE uses FRE). Authentication of handwriting: Methods include: (1) opinion of a lay witness who has familiarity with the handwriting (not acquired for litigation? Actually FRE 901(b)(2) allows a non-expert's opinion based on familiarity not acquired for the current litigation. But option A says "a non-expert who, in preparation for trial, has familiarized himself with the defendant's usual signature testifies that, in his opinion, the questioned signature is genuine." That is problematic because the familiarity was acquired for trial. Under FRE 901(b)(2), a non-expert may testify to handwriting if the familiarity was not acquired for the purposes of litigation. So this method is not accepted if the familiarity was acquired in preparation for trial. So A might be the exception. But let's check others.

Option B: The jury compares the questioned signature with an admittedly authentic sample. That is allowed under FRE 901(b)(3): "Comparison by an expert witness with specimens which have been authenticated" or by the trier of fact. So B is accepted.

Option C: Ancient document rule: A document that is at least 20 years old, in a place where it would be if authentic, and no suspicious circumstances. That is accepted under FRE 901(b)(8). So C is accepted.

Option D: Witness testifies that defendant admitted signature is his. That is direct evidence, authentication by testimony of a witness with knowledge (FRE 901(b)(1)) or by admission. So D is accepted.

Thus, the only one that is not an accepted method is A because the non-expert's familiarity must not be acquired for litigation. So answer is A.

But careful: The question says "each of the following is an accepted method ... EXCEPT". So we need to pick the one that is not accepted. So A is not accepted. Thus final answer: A.

Let's double-check: Under common law, some jurisdictions might allow lay opinion based on familiarity acquired for trial? But the MBE follows FRE. Typically, the rule is that a lay witness can give an opinion on handwriting only if the witness has personal knowledge of the handwriting from prior experience, not from studying for trial. So A is not accepted. So answer is A.</think>The correct answer is A because a non-expert witness must have familiarity with the defendant's signature that was not acquired in preparation for trial. Under Federal Rule of Evidence 901(b)(2), a lay witness may authenticate handwriting only if the familiarity was gained outside the context of litigation. Option A describes a witness who familiarized himself specifically for trial, which is not an accepted method. In contrast, options B, C, and D are all recognized methods: B allows the jury to compare samples (FRE 901(b)(3)), C invokes the ancient document rule (FRE 901(b)(8)), and D relies on an admission (FRE 901(b)(1)).

Final Answer Option: A
```
