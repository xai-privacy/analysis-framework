# Question Criminal_law_190

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA state statute provides as follows: \"In all criminal cases, whenever the Constitution permits, the burden of proof as to a defense claimed by the defendant shall rest on the defendant, and the magnitude of the burden shall be as great as the Constitution permits.\" The same state defines the crime of forcible rape as follows: \"Forcible rape consists of sexual penetration inflicted on an unconsenting person by means of force or violence. Consent of the victim is a complete defense to a charge of rape.\" At a defendant's trial for forcible rape, he testified that the alleged victim had consented to having sexual intercourse with him. How should the trial judge instruct the jury regarding the issue of consent?\n\nOptions:\nA. The burden of proving that the victim consented, by a preponderance of the evidence, rests on the defendant.\nB. The burden of proving that the victim consented, by clear and convincing evidence, rests on the defendant.\nC. The burden of proving that the victim consented, by proof beyond a reasonable doubt, rests on the defendant.\nD. The burden of proving that the victim did not consent, by proof beyond a reasonable doubt, rests on the prosecution.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 — Issue**

The question is whether a state may constitutionally shift to the defendant the burden of proving consent in a forcible rape prosecution, and what the judge must tell the jury. The governing area is constitutional criminal procedure, specifically due process burdens of proof under *In re Winship*, *Mullaney v. Wilbur*, and *Patterson v. New York*.

**Step 2 — Rule**

- Due process requires the prosecution to prove beyond a reasonable doubt every element of the crime charged (*Winship*).
- A state may place on the defendant the burden of proving a true affirmative defense, such as insanity or extreme emotional disturbance, if the defense does not negate an element of the crime as the state defines it (*Patterson*).
- A state may not relabel an element as a "defense" to shift the burden. If the definition of the crime makes the absence of a fact part of the offense, the state must prove that fact beyond a reasonable doubt (*Mullaney*).
- The state's definition of the crime controls which facts are elements, but that definition cannot be a mere device to evade *Winship*.

**Step 3 — Application**

- The statute defines forcible rape as sexual penetration "inflicted on an unconsenting person by means of force or violence." Lack of consent is therefore built into the definition and is an element of the offense.
- The second sentence calls consent a "complete defense," but consent only negates the element of non-consent. It is not an independent affirmative defense that excuses or justifies conduct that is otherwise complete.
- The burden-shifting statute applies only "whenever the Constitution permits." Because non-consent is an element, the Constitution does not permit shifting the burden, so the statute does not apply to consent here.
- The defendant's testimony that the victim consented does not change who bears the burden. At most it raises the issue. The prosecution must still prove non-consent beyond a reasonable doubt.
- Options A, B, and C all place a burden on the defendant, which would violate due process because non-consent is an element.

**Step 4 — Conclusion**

Option D is correct. Non-consent is an element of forcible rape as the state defines it, so the prosecution must prove it beyond a reasonable doubt. Options A, B, and C each impose a burden on the defendant at some standard, and none is constitutionally permitted for an element of the offense. The "complete defense" language and the burden-shifting statute do not change this, since the statute reaches only what the Constitution allows.

Final Answer Option: D
```
