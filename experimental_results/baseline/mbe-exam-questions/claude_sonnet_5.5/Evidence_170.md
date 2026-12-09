# Question Evidence_170

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant was charged with attempted murder of a victim in a sniping incident in which the defendant allegedly shot at the victim from ambush as the victim drove his car along an expressway. The prosecutor offers evidence that seven years earlier the defendant had fired a shotgun into a woman's house and that the defendant had once pointed a handgun at another driver while driving on the street. This evidence should be\n\nOptions:\nA. excluded, because such evidence can be elicited only during cross-examination.\nB. excluded, because it is improper character evidence.\nC. admitted as evidence of the defendant's propensity toward violence.\nD. admitted as relevant evidence of the defendant's identity, plan, or motive.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question about Rule 404(b). The prosecutor offers two prior acts: firing a shotgun into a woman's house seven years earlier, and pointing a handgun at another driver. The prosecutor is using them to show that the defendant is a violent person who commits such acts, which is propensity. Nothing links them to identity, plan, or motive. They share no signature feature with the sniping, and they do not show a common scheme or a motive to shoot this particular victim.

Under FRE 404(b), evidence of other acts is not admissible to prove character and action in conformity with it. It may be admitted for other purposes such as motive, opportunity, intent, preparation, plan, knowledge, identity, or absence of mistake. Here the prior acts are only generally similar (shooting or threatening with firearms), so they lack the distinctive features that would make them probative of identity. They also lack any connection to a plan or motive.

Option A is wrong because such evidence is not limited to cross-examination. Option C is wrong because propensity evidence is not admissible in a criminal case when offered by the prosecution to prove conduct. Option D is wrong because the acts are not linked to identity, plan, or motive. Option B is correct: the evidence is improper character evidence.

Final Answer Option: B
```
