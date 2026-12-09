# Question Evidence_081

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nIn litigation over the estate of a decedant who died intestate, a woman, who is eighteen years old, claimed to be the decedant's niece and entitled, therefore, to a share of his large estate. In support of her claim, the woman offered in evidence a Bible, properly identified as having belonged to the decedant's family, in the front of which was a list of family births, marriages, and deaths. The list recorded the woman's birth to the decedant's oldest sister. To prove that the woman is the decedant's niece, the Bible listing is\n\nOptions:\nA. admissible as an ancient document.\nB. admissible as a family record.\nC. inadmissible, because it is hearsay, not within any exception.\nD. inadmissible, because there was no showing of firsthand knowledge by the one who wrote it.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
The Bible entry is an out-of-court statement offered to prove the facts it asserts, namely the woman's birth to the decedant's oldest sister. That makes it hearsay unless an exception applies.

FRE 803(13) covers statements of fact about personal or family history contained in family records, such as Bibles, charts, engravings on rings, and inscriptions on family portraits or urns. A properly identified family Bible with a list of births, marriages, and deaths fits this exception squarely. The exception does not require that the declarant have firsthand knowledge, so option D is wrong.

Option A fails because the ancient document exception, FRE 803(16), applies to documents at least 20 years old. The woman is 18, so her birth entry cannot be that old. Option C fails because the family record exception applies.

Option B is the best answer.

Final Answer Option: B
```
