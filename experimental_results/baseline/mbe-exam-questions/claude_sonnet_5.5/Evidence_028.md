# Question Evidence_028

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff brought an action against the defendant for injuries received in an automobile accident, alleging negligence in that the defendant was speeding and inattentive. The plaintiff calls a witness to testify that the defendant had a reputation in the community for being a reckless driver and was known as a \"dare-devil.\" The witness' testimony is\n\nOptions:\nA. admissible as habit evidence.\nB. admissible, because it tends to prove that the defendant was negligent at the time of this collision.\nC. inadmissible, because the defendant has not offered testimony of his own good character.\nD. inadmissible to show negligence.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a civil negligence case, and the plaintiff offers reputation testimony that the defendant is a reckless driver. The evidence is character evidence offered to show that the defendant acted in conformity with that character on the occasion of the accident.

Under FRE 404(a), character evidence is generally inadmissible in civil cases to prove conduct in conformity. The exceptions apply mainly to criminal cases, such as a defendant's pertinent trait or a victim's trait. Those exceptions do not reach a civil negligence claim.

Option A fails because reputation for recklessness is not habit. Habit means a specific, regular response to a particular repeated situation, and general reputation does not qualify.

Option B fails because it describes the propensity inference, which is the very use that is forbidden.

Option C is wrong on its reasoning. The rule against the evidence does not depend on the defendant having offered good character evidence. In a civil case, even if the defendant offered good character, the rebuttal would generally not be allowed either, since the character evidence would not be admissible in the first place.

Option D is correct: the testimony is inadmissible to show negligence.

Final Answer Option: D
```
