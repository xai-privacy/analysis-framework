# Question Evidence_213

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued his insurance company for the proceeds of a casualty insurance policy covering his 60-foot yacht, claiming that the yacht was destroyed by an accidental fire. The company denied liability, claiming that the plaintiff hired his friend to set the fire. In the hospital the day after the fire, the friend, who had been badly burned in the fire, said to his wife, in the presence of an attending nurse, \"I was paid to set the fire.\" Two weeks later, the friend died of an infection resulting from the burns. At trial, the insurance company called the wife to testify to the friend's statement. Is the wife's testimony admissible over the plaintiff's objection?\n\nOptions:\nA. No, because the marital privilege survives the communicating spouse's death.\nB. No, because the statement was made after the conspiracy ended.\nC. Yes, because it is a statement against interest.\nD. Yes, because it is a statement by a co-conspirator.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question. The friend's statement, "I was paid to set the fire," is hearsay when offered for its truth. The friend died, so he is unavailable, and the statement exposes him to criminal liability (arson), which makes it a statement against penal interest under FRE 804(b)(3).

Option A: The marital communications privilege protects confidential communications between spouses. The statement was made in the presence of a nurse, so it was not confidential, and the privilege does not apply. Also, the privilege generally belongs to the communicating spouse or both spouses, and the plaintiff here is not a spouse.

Option B: The co-conspirator exception requires that the statement be made during and in furtherance of the conspiracy. A statement made after the fire, in the hospital to a wife, is neither. That makes B's reasoning partly accurate, but B's conclusion that the testimony is inadmissible is wrong, because the statement is admissible under another exception.

Option C: The statement is against the friend's penal interest, and he is unavailable because he died. It is admissible.

Option D: The statement was not made in furtherance of the conspiracy, so the co-conspirator exception does not apply.

The answer is C.

Final Answer Option: C
```
