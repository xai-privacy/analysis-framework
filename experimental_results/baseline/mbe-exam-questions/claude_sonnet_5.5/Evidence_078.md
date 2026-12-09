# Question Evidence_078

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nIn a plaintiff's antitrust suit against manufacturers of insulation, the plaintiff's interrogatories asked for information concerning total sales of insulation by each of the defendant manufacturers in a particular year. The defendants replied to the interrogatories by referring the plaintiff to the Insulation Manufacturers' Annual Journal for the information. If at trial, the plaintiff offers the journal as evidence of the sales volume, this evidence is\n\nOptions:\nA. admissible as an adoptive admission of the defendants.\nB. admissible as a business record.\nC. inadmissible, because it is hearsay, not within any exception.\nD. inadmissible as lacking sufficient authentication.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a well-known MBE question. The defendants answered the interrogatories by referring the plaintiff to the Journal for the sales information. That reference amounts to an adoption of the Journal's contents as their own answer, which makes it an adoptive admission under FRE 801(d)(2)(B). That rule covers a statement the party "manifested that it adopted or believed to be true."

**Option A** is correct because the defendants' written reference to the Journal as the source of their sales figures manifests adoption of its contents.

**Option B** is wrong. The Journal is not the defendants' own business record, and the publisher is not shown to have a business duty to report accurate figures. The commercial publications exception, FRE 803(17), could arguably apply, but that is not the option offered.

**Option C** is wrong because the adoptive admission rule takes the evidence out of the hearsay prohibition.

**Option D** is wrong because the defendants' own interrogatory answer identifying the Journal supplies authentication.

Final Answer Option: A
```
