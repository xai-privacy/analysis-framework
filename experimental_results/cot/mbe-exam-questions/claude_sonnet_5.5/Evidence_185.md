# Question Evidence_185

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA defendant was charged in federal court with selling a controlled substance (heroin) in interstate commerce. At trial, the prosecutor introduced evidence that the defendant obtained the substance from a supplier in Kansas City and delivered it in Chicago. The defendant denied that the substance in question was heroin, but he introduced no contrary evidence on the issue of transportation. Which of the following instructions regarding judicial notice may the judge legitimately give the jury?\n\nOptions:\nA. \"If you find that the defendant obtained the drugs in Kansas City and delivered them to Chicago, I instruct you to find that the substance was sold in an interstate transaction.\"\nB. \"If you find that the defendant obtained the drugs in Kansas City and delivered them to Chicago, then the burden of persuasion is on the defendant to establish that the transaction was not interstate.\"\nC. \"If you find that the defendant obtained the drugs in Kansas City and delivered them to Chicago, then you may, but you are not required to, find that the transaction was interstate in nature.\"\nD. \"I instruct you that there is a presumption that the substance was sold in an interstate transaction, but the burden of persuasion on that issue is still on the government.\"\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**

The question is what instruction a federal judge may give a criminal jury about the interstate element of the offense. The element is to be established through judicial notice of geography: Kansas City and Chicago are in different states. The governing areas are judicial notice under Federal Rule of Evidence 201 and the constitutional limits on directing a verdict or shifting burdens in a criminal case.

**Step 2 – Rule**

- Under FRE 201(b), a court may judicially notice a fact that is not subject to reasonable dispute because it is generally known in the territorial jurisdiction or can be accurately and readily determined from reliable sources. Geography is a classic example.
- Under FRE 201(f), in a civil case the jury must accept the noticed fact as conclusive. In a criminal case the court must instruct the jury that it *may or may not* accept the noticed fact as conclusive.
- The Due Process Clause (*In re Winship*) requires the government to prove every element beyond a reasonable doubt. Judges may not direct a verdict against the accused on an element. Mandatory or conclusive presumptions and burden-shifting on an element are unconstitutional (*Sandstrom*, *Francis v. Franklin*). Only permissive inferences are allowed.
- Interstate commerce is an element of the offense here.

**Step 3 – Application**

- The interstate character of a Kansas City-to-Chicago transaction can be judicially noticed. The two cities are in different states, and either Kansas City, Missouri or Kansas City, Kansas is in a different state from Chicago. The defendant offered no contrary evidence on transportation.
- Even so, this is a criminal case, so the jury keeps the power to reject the noticed fact.
- **A:** "I instruct you to find" is a mandatory direction on an element. It violates FRE 201(f) and the right to a jury determination.
- **B:** It shifts the burden of persuasion on an element to the defendant. This is unconstitutional.
- **C:** It states a permissive inference ("may, but are not required to"). This matches FRE 201(f) and is constitutionally valid.
- **D:** It calls the inference a "presumption," which suggests a mandatory effect on the jury. It also does not track the required judicial-notice language that the jury may or may not accept the fact. It is confusing and risks undermining the government's burden.

**Step 4 – Conclusion**

Only option C leaves the final decision on the interstate element with the jury, as FRE 201(f) and due process require. A directs a finding, B shifts the burden of persuasion, and D uses presumption language that could be read as mandatory.

Final Answer Option: C
```
