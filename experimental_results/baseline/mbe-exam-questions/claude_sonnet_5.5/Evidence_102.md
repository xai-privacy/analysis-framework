# Question Evidence_102

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA plaintiff sued a defendant for damages for back injuries received in a car wreck. The defendant disputed the damages and sought to prove that the plaintiff's disability, if any, resulted from a childhood horseback riding accident. The plaintiff admitted to the childhood accident but contended it had no lasting effect. The plaintiff calls an orthopedist who had never examined the plaintiff and poses to the physician a hypothetical question as to the cause of the disability that omits any reference to the horseback riding accident. The question was not provided to opposing counsel before trial. The best ground for objecting to this question would be that\n\nOptions:\nA. the physician lacked firsthand knowledge concerning the plaintiff's condition.\nB. the hypothetical question omitted a clearly significant fact.\nC. hypothetical questions are no longer permitted.\nD. sufficient notice of the hypothetical question was not given to opposing counsel before trial.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic MBE evidence question on hypothetical questions put to expert witnesses.

**Option A** is wrong. Under FRE 703, an expert may base an opinion on facts or data that the expert has been made aware of, so personal examination of the plaintiff is not required.

**Option C** is wrong. Hypothetical questions are still permitted. They are simply no longer required, since FRE 705 allows an expert to give an opinion without first disclosing the underlying facts.

**Option D** is wrong. No rule requires that a hypothetical question be disclosed to opposing counsel before trial.

**Option B** is the best answer. A hypothetical question must include the facts that are material to the opinion, and it may not be misleading. Here the horseback riding accident is a clearly significant fact because the defendant's whole theory is that the disability came from it, and the plaintiff admitted the accident occurred. Omitting it makes the hypothetical misleading and incomplete. Opposing counsel may object on that basis, and may also bring the omission out on cross-examination.

Final Answer Option: B
```
