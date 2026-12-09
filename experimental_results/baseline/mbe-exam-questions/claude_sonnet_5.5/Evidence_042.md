# Question Evidence_042

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nThe driver of a car and three passengers were injured when their car was struck by a truck owned by Mammoth Corporation and driven by a Mammoth employee. A second Mammoth employee was riding as a passenger in the truck. The issues in this case include the negligence of the Mammoth employee in driving too fast and failing to wear glasses, and the negligence of the driver of the car in failing to yield the right of way. The car driver's counsel seeks to introduce the written statement from the Mammoth truck’s passenger that the Mammoth employee had left his glasses (required by his operator's license) at the truck stop when they had left five minutes before the accident. The judge should rule the statement admissible only if\n\nOptions:\nA. The driver of the car first proves that the truck passenger is an agent of Mammoth and that the statement concerned a matter within the scope of his agency.\nB. The driver of the car produces independent evidence that the Mammoth employee who was driving was not wearing corrective lenses at the time of the accident.\nC. The truck passenger is shown to be beyond the process of the court and unavailable to testify.\nD. the statement was under oath in affidavit form.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a hearsay question. The statement is a written statement by Mammoth's truck passenger, offered against Mammoth. The only plausible non-hearsay route is FRE 801(d)(2)(D), a statement by a party's agent or employee on a matter within the scope of that relationship, made during the relationship.

Option A tracks that rule. The proponent must show that the passenger was Mammoth's agent or employee and that the statement concerned a matter within the scope of that relationship. The passenger's employment is given. Whether the glasses matter falls within the scope of his employment is the contested point, since he was merely a passenger. Under the federal rule, the statement can be considered in deciding the question, but it cannot alone establish the scope of the relationship. Under the traditional common-law view, the proponent must show that the agent had authority to speak. The question's "only if" phrasing points to A as the foundational requirement for admissibility under the exception.

Option B is wrong because independent evidence that the driver was not wearing glasses is a relevance matter and is not required for admissibility.

Option C is wrong because unavailability is required for the former testimony or declaration against interest exceptions, not for an admission by a party-opponent.

Option D is wrong because an oath is not required for an admission.

Note that the bar exam answer treats the scope requirement as a condition. Whether a passenger's statement about the driver's glasses is within the scope of his employment is debatable, but A is still the best choice.

Final Answer Option: A
```
