# Question Evidence_153

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant is on trial for the murder of his father. The defendant's defense is that he shot his father accidentally. The prosecutor calls a witness, a police officer, to testify that on two occasions in the year prior to this incident, he had been called to the defendant's home because of complaints of loud arguments between the defendant and his father, and had found it necessary to stop the defendant from beating his father. The evidence is\n\nOptions:\nA. inadmissible, because it is improper character evidence.\nB. inadmissible, because the witness lacks first-hand knowledge of who started the quarrels.\nC. admissible to show that the defendant killed his father intentionally.\nD. admissible to show that the defendant is a violent person.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question. The defendant claims the shooting was accidental, so the prosecutor offers prior acts of violence by the defendant against the victim. Under FRE 404(b), evidence of other acts is admissible to prove motive, intent, absence of mistake or accident, and similar non-propensity purposes. The prior beatings of the father show hostility and ill will toward him, which makes an intentional killing more likely than an accident.

Option A is wrong because the evidence is offered for a non-character purpose (intent and absence of accident), not only to show propensity.

Option B is wrong because the officer personally observed the defendant beating his father and had to stop him. That is first-hand knowledge, and who started the quarrels is irrelevant.

Option D is wrong because showing the defendant is a violent person is a propensity use, which is forbidden.

Option C is correct. The evidence is admissible to show intent and absence of accident.

Final Answer Option: C
```
