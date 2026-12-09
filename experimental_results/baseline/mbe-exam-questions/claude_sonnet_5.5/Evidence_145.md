# Question Evidence_145

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for breach of a commercial contract in which the defendant had agreed to sell the plaintiff all of the plaintiff's requirements for widgets. The plaintiff called an expert witness to testify as to damages. The defendant seeks to show that the expert witness had provided false testimony as a witness in his own divorce proceedings. This evidence should be\n\nOptions:\nA. admitted only if elicited from the expert witness on cross-examination.\nB. admitted only if the false testimony is established by clear and convincing extrinsic evidence.\nC. excluded, because it is impeachment on a collateral issue.\nD. excluded, because it is improper character evidence.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This looks like a recalled MBE question about FRE 608(b). Specific instances of a witness's conduct that are probative of untruthfulness may be inquired into on cross-examination, but extrinsic evidence is not admissible to prove them. Perjury in a divorce proceeding is clearly probative of untruthfulness.

Option A: The defendant may ask the expert about the false testimony on cross-examination, at the court's discretion, and may not prove it by extrinsic evidence. "Admitted only if elicited from the expert witness on cross-examination" fits this rule.

Option B: Extrinsic evidence is barred under 608(b), and a clear-and-convincing standard has no role in this context. This option is wrong.

Option C: The evidence is impeachment on a collateral matter, but 608(b) allows inquiry on cross-examination into collateral matters bearing on truthfulness. The collateral-matter rule only bars extrinsic evidence. Calling the evidence excludable for being collateral overstates the rule, so C is wrong.

Option D: This is character evidence, but 608(b) expressly permits it for truthfulness. D is wrong.

The best answer is A.

Final Answer Option: A
```
