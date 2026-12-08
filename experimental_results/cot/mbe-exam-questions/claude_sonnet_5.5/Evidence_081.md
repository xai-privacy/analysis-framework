# Question Evidence_081

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nIn litigation over the estate of a decedant who died intestate, a woman, who is eighteen years old, claimed to be the decedant's niece and entitled, therefore, to a share of his large estate. In support of her claim, the woman offered in evidence a Bible, properly identified as having belonged to the decedant's family, in the front of which was a list of family births, marriages, and deaths. The list recorded the woman's birth to the decedant's oldest sister. To prove that the woman is the decedant's niece, the Bible listing is\n\nOptions:\nA. admissible as an ancient document.\nB. admissible as a family record.\nC. inadmissible, because it is hearsay, not within any exception.\nD. inadmissible, because there was no showing of firsthand knowledge by the one who wrote it.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether an entry in a family Bible listing the woman's birth to the decedant's sister can be admitted to prove her parentage and family relationship. The area of law is hearsay under the Federal Rules of Evidence, specifically the exception for statements of personal or family history and records of family history.

**Step 2 — Rule**

- Hearsay is an out-of-court statement offered to prove the truth of the matter asserted. It is inadmissible unless an exception applies.
- FRE 803(13), Family Records: statements of fact about personal or family history contained in a family record, such as a Bible, genealogy, chart, engraving on a ring, inscription on a portrait, or engraving on an urn or burial marker, are admissible.
- The exception requires no showing that the declarant is unavailable.
- It requires no showing of the declarant's personal knowledge. The family-history exceptions are traditionally relaxed on this point.
- Ancient documents, FRE 803(16), require a document at least 20 years old (30 under the pre-2000 rule) whose authenticity is established. Under the amended rules it applies only to statements in documents that are at least 20 years old.
- Authentication is a separate requirement. Here, the Bible is properly identified as belonging to the decedant's family.

**Step 3 — Application**

- The Bible entry is an out-of-court assertion offered to prove that the woman was born to the decedant's sister, so it is hearsay.
- The Bible is a family record, and it is properly identified as the decedant's family's Bible.
- The entry concerns births, marriages, and deaths, which are matters of family history. This fits FRE 803(13) squarely.
- The woman is 18, so the entry is at most 18 years old. It cannot be an ancient document under the 20-year (or 30-year) requirement. Option A fails.
- Personal knowledge of the writer is not required for family-history records. Option D fails.
- Because an exception applies, Option C fails.

**Step 4 — Conclusion**

The Bible listing is admissible as a family record. Option A fails because the document is not old enough. Option C fails because a hearsay exception applies. Option D fails because firsthand knowledge is not required for family-history exceptions.

Final Answer Option: B
```
