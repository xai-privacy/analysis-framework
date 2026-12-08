# Question Evidence_116

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA plaintiff sued a defendant for unlawfully using the plaintiff's idea for an animal robot as a character in the defendant's science fiction movie. The defendant admitted that he had received a model of an animal robot from the plaintiff, but he denied that it had any substantial similarity to the movie character. After the model had been returned to the plaintiff, the plaintiff destroyed it. In order for the plaintiff to testify to the appearance of the model, the plaintiff\n\nOptions:\nA. must show that he did not destroy the model in bad faith.\nB. must give advance notice of his intent to introduce the oral testimony.\nC. must introduce a photograph of the model if one exists.\nD. need not do any of the above, because the \"best evidence rule\" applies only to writings, recordings, and photographs.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**
The question is whether the plaintiff may testify to the appearance of a destroyed three-dimensional model without satisfying any foundational requirement. The governing area is the law of evidence, specifically the best evidence rule (Article X of the Federal Rules of Evidence, FRE 1001–1008) and its scope.

**Step 2 — Rule**
- FRE 1002 (the best evidence rule) requires the original when a party seeks to prove the content of a writing, recording, or photograph.
- FRE 1001 defines "writings," "recordings," and "photographs" as letters, words, numbers or their equivalent, sounds, and photographic images. Tangible objects are not included.
- When the evidence is a tangible object, the party may prove its characteristics through testimony from a witness with personal knowledge (FRE 602, 701). The best evidence rule does not apply.
- Even where the rule applies, FRE 1004(a) excuses the original if it was lost or destroyed, unless the proponent acted in bad faith. That is the exception option A alludes to.
- The rule has no advance-notice requirement for oral testimony. The notice-type provisions in the rules are not triggered here.
- A photograph of the model would be secondary evidence, and no rule requires its use.

**Step 3 — Application**
- The model is a three-dimensional object, not a writing, recording, or photograph. The best evidence rule is therefore not triggered.
- The plaintiff saw and made the model, so he has personal knowledge and can describe its appearance.
- Because the rule does not apply, the bad-faith limitation in FRE 1004 never comes into play. His destruction of the model does not bar his testimony, though the defendant might use it to argue weight or credibility.
- No notice requirement exists for this testimony.
- Even if a photograph of the model exists, the plaintiff is not required to introduce it. A photograph would not be the "original" of the model. It would be only one way of proving the model's appearance.

**Step 4 — Conclusion**
- **A** is wrong. The bad-faith showing is part of the FRE 1004 exception to the best evidence rule, which is not in play for tangible objects.
- **B** is wrong. No rule requires advance notice of intent to offer oral testimony here.
- **C** is wrong. A photograph is not required, because the best evidence rule does not reach the model, and the model's appearance can be proved by testimony.
- **D** is correct. The best evidence rule applies only to writings, recordings, and photographs, so the plaintiff need not satisfy A, B, or C.

Final Answer Option: D
```
