# Question Evidence_161

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for injuries suffered in a car accident allegedly caused by brakes that had been negligently repaired by the defendant. At a settlement conference, the plaintiff exhibited the brake shoe that caused the accident and pointed out the alleged defect to an expert, whom the defendant had brought to the conference. No settlement was reached. At trial, the brake shoe having disappeared, the plaintiff seeks to testify concerning the condition of the shoe. The plaintiff's testimony is\n\nOptions:\nA. admissible, because the defendant's expert had been able to examine the shoe carefully.\nB. admissible, because the plaintiff had personal knowledge of the shoe's condition.\nC. inadmissible, because the brake shoe was produced and examined as a part of settlement negotiations.\nD. inadmissible, unless the plaintiff establishes that the disappearance was not his fault.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic MBE question on FRE 408 and the best evidence rule.

**Best evidence rule (FRE 1002).** The rule applies to proving the content of writings, recordings, and photographs. A brake shoe is none of these, so the rule does not require the physical object. The plaintiff may testify from personal knowledge about the shoe's condition. Even if the rule applied, FRE 1004 excuses the original when it has been lost, unless the proponent lost it in bad faith. That makes option D wrong.

**FRE 408.** Rule 408 bars evidence of conduct or statements made during compromise negotiations when offered to prove or disprove the validity or amount of a disputed claim. It does not make physical evidence immune from discovery or use at trial just because it was shown at a settlement conference. The brake shoe existed independently of the negotiations. The plaintiff is testifying about the shoe's condition, which he observed before the conference, and he is not offering statements made in negotiations. So C is wrong. The shoe's display does not make facts about it inadmissible, because the rule protects statements and offers, not pre-existing facts.

**Option A.** The expert's examination is not the reason the testimony is admissible. Admissibility rests on the plaintiff's personal knowledge, so A gives the wrong basis.

**Option B.** The plaintiff has personal knowledge of the shoe's condition (FRE 602), and the best evidence rule does not apply to objects. So the testimony is admissible.

Final Answer Option: B
```
