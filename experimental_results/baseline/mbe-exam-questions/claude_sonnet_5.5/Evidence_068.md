# Question Evidence_068

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nIn a plaintiff's personal injury action, a physician who had no previous knowledge of the matter sat in court and heard all the evidence about the plaintiff's symptoms and conditions. The physician is called to give her opinion whether the plaintiff's injuries are permanent. May the physician so testify?\n\nOptions:\nA. Yes, provided she first identifies the data on which her opinion is based.\nB. Yes, because an expert may base her opinion on facts made known to her at the trial.\nC. No, because she has no personal knowledge of the plaintiff's condition.\nD. No, because permanence of injury is an issue to be decided by the jury.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic evidence question under FRE 703. An expert may base an opinion on facts or data that she has personally observed or that were made known to her at the hearing. A physician who sat through the trial and heard the testimony about the plaintiff's symptoms may answer a hypothetical-type question or give an opinion based on that testimony.

Option A is wrong because the modern rule does not require the expert to identify the underlying data before giving an opinion. FRE 705 allows the expert to give the opinion first, and the data can be brought out on cross-examination.

Option B is correct. Rule 703 expressly permits an expert to base an opinion on facts made known to her at the hearing.

Option C is wrong because an expert, unlike a lay witness, need not have personal knowledge of the facts underlying her opinion.

Option D is wrong because Rule 704 abolishes the ultimate-issue objection, and permanence of injury is a medical question suited to expert opinion in any event.

Final Answer Option: B
```
