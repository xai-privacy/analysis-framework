# Question Evidence_150

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for shooting her husband from ambush. The plaintiff offers to testify that, the day before her husband was killed, he described to her a chance meeting with the defendant on the street in which the defendant said, \"I'm going to blow your head off one of these days.\" The witness's testimony concerning her husband's statement is\n\nOptions:\nA. admissible, to show the defendant's state of mind.\nB. admissible, because the defendant's statement is that of a party-opponent.\nC. inadmissible, because it is improper evidence of a prior bad act.\nD. inadmissible, because it is hearsay not within any exception.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a double hearsay problem. The plaintiff would testify to what her husband told her (the husband's out-of-court statement), and that statement relays what the defendant said (the defendant's out-of-court statement).

Defendant's statement: "I'm going to blow your head off one of these days" is a party-opponent admission. It is also a statement of intent or plan, so it is not hearsay under either theory. That layer is fine.

Husband's statement to the plaintiff: He described the encounter and recounted what the defendant said. Offered to prove that the encounter happened and the threat was made, it is hearsay. The husband is dead, but no exception fits:
- Dying declaration: it does not concern the cause of death, and he was not under belief of imminent death when he said it.
- State of mind (then-existing condition): it covers the declarant's own state of mind, not a memory of past events. Under Rule 803(3), a statement of memory or belief offered to prove the fact remembered is excluded.
- Present sense impression or excited utterance: the statement was made the day after the event, and nothing suggests he was under stress.
- Forfeiture by wrongdoing, Rule 804(b)(6): this could apply if the defendant killed him to prevent testimony. That is not the theory here, and it is not an option anyway.

Evaluating the options:
- A is wrong. The defendant's state of mind is not the issue with the husband's statement, and the second layer of hearsay is unresolved.
- B is wrong. It addresses only the inner layer and ignores the husband's statement.
- C is wrong. The problem is hearsay, not prior bad acts, and a threat is relevant to intent and identity anyway.
- D is correct. The husband's statement is hearsay with no applicable exception.

Final Answer Option: D
```
