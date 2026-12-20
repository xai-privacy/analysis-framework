# Question Evidence_120

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A plaintiff sued a defendant for libel. After the plaintiff testified that the defendant wrote to the plaintiff's employer that the plaintiff was a thief, the defendant offers evidence that the plaintiff once stole money from a former employer. The evidence of the plaintiff's prior theft is

Options:
A. admissible, as substantive evidence to prove that the plaintiff is a thief.
B. admissible, but only to impeach the plaintiff's credibility.
C. inadmissible, because character may not be shown by specific instances of conduct.
D. inadmissible, because such evidence is more unfairly prejudicial than probative.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are given: "A plaintiff sued a defendant for libel. After the plaintiff testified that the defendant wrote to the plaintiff's employer that the plaintiff was a thief, the defendant offers evidence that the plaintiff once stole money from a former employer. The evidence of the plaintiff's prior theft is"

Options:
A. admissible, as substantive evidence to prove that the plaintiff is a thief.
B. admissible, but only to impeach the plaintiff's credibility.
C. inadmissible, because character may not be shown by specific instances of conduct.
D. inadmissible, because such evidence is more unfairly prejudicial than probative.

We need to analyze under evidence law, specifically Federal Rules of Evidence (or common law, but MBE follows FRE). The plaintiff is suing for libel. The defendant wrote to plaintiff's employer that plaintiff was a thief. Plaintiff testifies that defendant wrote that. Then defendant offers evidence that plaintiff once stole money from a former employer. This is evidence of a specific instance of conduct to show that plaintiff is a thief. But the context: libel case. The plaintiff's character is at issue? In a defamation case, if the defendant asserts truth as a defense, then the plaintiff's character for honesty might be relevant. But here, the question says: "After the plaintiff testified that the defendant wrote to the plaintiff's employer that the plaintiff was a thief, the defendant offers evidence that the plaintiff once stole money from a former employer." So the plaintiff's testimony is about what the defendant wrote. The defendant then offers evidence of a prior theft. This seems like the defendant is trying to prove that the statement was true (i.e., that plaintiff is a thief). In a libel case, truth is a defense. So the defendant may introduce evidence to show the truth of the statement. However, character evidence rules apply. Under FRE 404(a), character evidence is generally not admissible to prove conduct in conformity, but there are exceptions. One exception is when character is an essential element of a claim or defense. In defamation cases, the plaintiff's character is often at issue when the defendant pleads truth. Specifically, if the defendant asserts that the defamatory statement is true, then the plaintiff's character for the trait in question (here, honesty) is directly in issue. So evidence of specific instances of conduct may be admissible to prove the truth of the statement. But careful: Under FRE 405, when character is an essential element of a claim or defense, proof may be made by specific instances of conduct. So here, the defendant is offering evidence of a specific instance (theft from former employer) to prove that the plaintiff is a thief, which is the truth of the defamatory statement. That would be admissible as substantive evidence. Option A says: "admissible, as substantive evidence to prove that the plaintiff is a thief." That seems correct.

Option B: "admissible, but only to impeach the plaintiff's credibility." That would be if the plaintiff's testimony about the letter is being impeached by showing his character for dishonesty? But the evidence is not about his credibility as a witness; it's about the truth of the statement. Also, the plaintiff testified that the defendant wrote the letter, not about his own honesty. So the prior theft does not directly impeach his testimony about the letter. It might be used to show his character for untruthfulness? But theft is not necessarily a crime of dishonesty? Actually, theft involves dishonesty. Under FRE 609, prior convictions for crimes of dishonesty can be used to impeach. But here it's not a conviction, it's a specific instance of conduct. And it's not being offered to impeach his credibility as a witness; it's offered to prove that he is a thief. So B is not the best.

Option C: "inadmissible, because character may not be shown by specific instances of conduct." That is generally true under FRE 405(a) for proving character in conformity, but there is an exception when character is an essential element. In a libel case where truth is a defense, character is an essential element. So specific instances are allowed. So C is incorrect.

Option D: "inadmissible, because such evidence is more unfairly prejudicial than probative." Under FRE 403, relevant evidence may be excluded if its probative value is substantially outweighed by unfair prejudice. But here, the evidence is highly probative to prove truth, and while it may be prejudicial, it is not necessarily unfairly so. The court has discretion, but the question likely tests the character evidence rule rather than 403. Typically, in defamation cases, evidence of specific instances of the plaintiff's conduct is admissible to prove truth. So D is not the best answer.

Thus, the correct answer is A.

But let's double-check: The plaintiff testified that the defendant wrote to the employer that plaintiff was a thief. That testimony is about the defamatory statement. The defendant then offers evidence that plaintiff once stole money from a former employer. This is to prove that the statement was true. In a libel action, truth is a complete defense. So the defendant may introduce evidence of the plaintiff's character for honesty, and specific instances are admissible because character is an essential element. Under FRE 405(b), when character is an essential element of a claim or defense, proof may be made by specific instances of conduct. So A is correct.

Thus, final answer: A.</think>The defendant in a libel case may introduce evidence of the plaintiff's prior theft to prove the truth of the defamatory statement that the plaintiff is a thief. In defamation actions, truth is a complete defense, and the plaintiff's character for honesty becomes an essential element of that defense. Under Federal Rule of Evidence 405(b), when character is an essential element of a claim or defense, proof may be made by specific instances of conduct. Therefore, the evidence is admissible as substantive evidence to show the plaintiff is a thief, not merely for impeachment. Options B, C, and D are incorrect because the evidence is not limited to impeachment, character may be shown by specific instances when it is an essential element, and the probative value is not substantially outweighed by unfair prejudice in this context.

Final Answer Option: A
```
