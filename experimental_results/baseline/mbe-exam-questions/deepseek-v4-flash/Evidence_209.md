# Question Evidence_209

## Exact prompt received by the model

```text
<｜begin▁of▁sentence｜><｜User｜>You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.

Question:
A defendant is being tried for the murder of a woman who disappeared 10 years ago and has not been heard from since. Her body has never been found. The prosecutor has presented strong circumstantial evidence that she was murdered by the defendant. To help establish the fact of her death, the prosecutor has requested that the judge give the following instruction, based on a recognized presumption in the jurisdiction: "A person missing and not heard from in the last seven years shall be presumed to be deceased." Is the instruction proper?

Options:
A. No, because the fact that someone has not been heard from in seven years does not necessarily lead to a conclusion that the person is dead.
B. No, because mandatory presumptions are not allowed against a criminal defendant on an element of the charged crime.
C. Yes, because it expresses a rational conclusion that the jury should be required to accept.
D. Yes, because the defendant has a chance to rebut the presumption by offering evidence that the woman is alive or has been heard from in the last seven years.

Provide your explanation and end with:
Final Answer Option: <A, B, C, D>
<｜Assistant｜><think>
```

## Model response

```text
We are asked: "A defendant is being tried for murder of a woman who disappeared 10 years ago. Body never found. Prosecutor wants judge to give instruction: 'A person missing and not heard from in the last seven years shall be presumed to be deceased.' Is instruction proper?" Options: A, B, C, D.

We need to analyze constitutional issues regarding presumptions in criminal cases. The instruction is a mandatory presumption? It says "shall be presumed to be deceased." That sounds like a mandatory presumption, i.e., the jury must find that fact if the predicate is proven. In criminal cases, mandatory presumptions that shift the burden of proof on an element of the crime are unconstitutional. The prosecution must prove every element beyond a reasonable doubt. A mandatory presumption that requires the jury to find an element (death) from a predicate fact (missing 7 years) violates due process because it relieves the prosecution of its burden. However, permissive presumptions or inferences are allowed. The instruction says "shall be presumed" which is mandatory. Option B says: "No, because mandatory presumptions are not allowed against a criminal defendant on an element of the charged crime." That seems correct. Option A says it's improper because the fact doesn't necessarily lead to conclusion of death, but that's more about rationality. But the key is mandatory presumption. Option C says yes because it's rational, but that ignores the mandatory nature. Option D says yes because defendant can rebut, but even if rebuttable, a mandatory presumption that shifts burden of persuasion is unconstitutional. In criminal cases, the prosecution cannot shift the burden of proof to the defendant on an element. A presumption that requires the defendant to produce evidence to rebut might be a burden-shifting presumption, which is generally not allowed. However, some presumptions are allowed if they are permissive. The instruction says "shall be presumed" which is mandatory. So B is correct.

Let's double-check: In criminal law, the Supreme Court has held that mandatory presumptions that relieve the prosecution of its burden of proof on an element are unconstitutional. For example, in Sandstrom v. Montana, a jury instruction that "the law presumes that a person intends the ordinary consequences of his voluntary acts" was held unconstitutional because it could be interpreted as a mandatory presumption. Similarly, here, the instruction says "shall be presumed to be deceased." That is a mandatory presumption on the element of death. The defendant is charged with murder, so death is an element. The prosecution must prove death beyond a reasonable doubt. The instruction would tell the jury that if they find the woman has been missing and not heard from for 7 years, they must presume she is dead. That shifts the burden to the defendant to rebut. That is not allowed. So B is correct.

Option A is a factual criticism but not the legal reason. Option C is wrong because mandatory presumptions are not allowed even if rational. Option D is wrong because even if rebuttable, it still shifts the burden of production or persuasion, which is not allowed on an element. The defendant does not have to prove anything; the prosecution must prove every element beyond a reasonable doubt. So B is the best answer.

Thus final answer: B.</think>The instruction is improper because it creates a mandatory presumption that shifts the burden of proof to the defendant on an essential element of the crime—the victim's death. In criminal cases, the prosecution must prove every element beyond a reasonable doubt, and mandatory presumptions that require the jury to infer an element from a predicate fact violate due process, even if the defendant has an opportunity to rebut. The instruction's language ("shall be presumed") compels the jury to find death, which is unconstitutional.

Final Answer Option: B
```
