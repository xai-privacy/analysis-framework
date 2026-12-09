# Question Evidence_105

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA man and his friend were charged with conspiracy to dispose of a stolen diamond necklace. The friend jumped bail and cannot be found. Proceeding to trial against the man alone, the prosecutor calls the friend's girlfriend as a witness to testify that the friend confided to her that \"[the man] said I still owe him some of the money from selling that necklace.\" The witness' testimony is\n\nOptions:\nA. admissible as evidence of a statement by party-opponent.\nB. admissible as evidence of a statement against interest by the friend.\nC. inadmissible, because the friend's statement was not in furtherance of the conspiracy.\nD. inadmissible, because the friend is not shown to have firsthand knowledge that the necklace was stolen.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This looks like a known MBE question. The friend told his girlfriend that the man said the friend still owes him money from selling the necklace. There are two layers of hearsay: the man's statement to the friend, and the friend's statement to the girlfriend.

First layer: the man's statement to the friend is a party-opponent admission under FRE 801(d)(2)(A), so it is not hearsay.

Second layer: the friend's statement to the girlfriend is offered for its truth. The friend is a co-conspirator, but the statement was a confidence to a girlfriend, not made in furtherance of the conspiracy, so 801(d)(2)(E) does not apply. It is not a statement of the friend's own admission against the man, because the friend is not a party in this trial. It could qualify as a statement against interest under 804(b)(3), since the friend is unavailable (he jumped bail and cannot be found) and the statement acknowledges he owes money from selling the necklace, which exposes him to criminal liability. But the statement was made to a girlfriend in confidence, so it is plausibly against his penal interest. Even so, the friend's statement "the man said I still owe him" is against his interest in admitting that he sold the necklace and owes proceeds.

Option B says it is admissible as a statement against interest by the friend. That fits: the friend is unavailable, and the statement is against his penal interest. The embedded man's statement is a party admission, which covers the second layer. Option A is inadequate alone because it ignores the friend's hearsay layer. Option C is right that it was not in furtherance, but the statement is still admissible under another exception, so C is wrong. Option D is wrong because the friend's knowledge that the necklace was stolen is not required here.

The answer is B.

Final Answer Option: B
```
