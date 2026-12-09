# Question Evidence_045

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nThe defendant is charged with the murder of the deceased. The prosecutor introduced testimony of a police officer that the deceased told a priest, administering the last rites, \"I was stabbed by [the defendant]. Since I am dying, tell him I forgive him.\" Thereafter, the defendant's attorney offers the testimony of a friend that the day before, when the deceased believed he would live, he stated he had been stabbed by an old enemy, not the defendant. The testimony of the friend is\n\nOptions:\nA. admissible under an exception to the hearsay rule.\nB. admissible to impeach the dead declarant.\nC. inadmissible, because it goes to the ultimate issue in the case.\nD. inadmissible, because it is irrelevant to any substantive issue in this case.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a known MBE question. The deceased's statement to the priest is a dying declaration, admitted under FRE 804(b)(2). Under FRE 806, when a hearsay statement has been admitted, the declarant's credibility may be attacked by any evidence that would be admissible if the declarant had testified as a witness. That includes inconsistent statements, and no foundation is required.

The friend's testimony reports the deceased's prior statement that an old enemy stabbed him, which is inconsistent with the dying declaration. It is hearsay if offered for its truth, because the deceased did not believe death was imminent when he made it, so it does not qualify as a dying declaration. It is admissible, however, to impeach the declarant under Rule 806.

Option A is doubtful because no hearsay exception covers the statement. It was made when the deceased expected to live, so the dying-declaration exception does not apply. Option B fits, since it is a prior inconsistent statement used to impeach the hearsay declarant. Option C is wrong because ultimate-issue testimony is not barred. Option D is wrong because the statement is relevant to credibility.

The statement is admissible only for impeachment, not for its truth, and that is exactly what B says.

Final Answer Option: B
```
