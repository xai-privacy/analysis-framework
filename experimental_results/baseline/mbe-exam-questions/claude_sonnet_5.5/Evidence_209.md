# Question Evidence_209

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA defendant is being tried for the murder of a woman who disappeared 10 years ago and has not been heard from since. Her body has never been found. The prosecutor has presented strong circumstantial evidence that she was murdered by the defendant. To help establish the fact of her death, the prosecutor has requested that the judge give the following instruction, based on a recognized presumption in the jurisdiction: \"A person missing and not heard from in the last seven years shall be presumed to be deceased.\" Is the instruction proper?\n\nOptions:\nA. No, because the fact that someone has not been heard from in seven years does not necessarily lead to a conclusion that the person is dead.\nB. No, because mandatory presumptions are not allowed against a criminal defendant on an element of the charged crime.\nC. Yes, because it expresses a rational conclusion that the jury should be required to accept.\nD. Yes, because the defendant has a chance to rebut the presumption by offering evidence that the woman is alive or has been heard from in the last seven years.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a question about presumptions in criminal cases. Under Sandstrom v. Montana and Francis v. Franklin, a jury instruction that creates a mandatory presumption ("shall be presumed") on an element of the crime violates due process. It shifts the burden of proof, or relieves the prosecution of its burden, on an element. Death of the victim is an element of murder. The instruction says "shall be presumed," which the jury would read as mandatory. A permissive inference ("may infer") would be acceptable if rational.

Option B states this rule: mandatory presumptions are not allowed against a criminal defendant on an element of the charged crime.

Option A is wrong because the seven-year presumption is a recognized and rational one. Option C is wrong because in a criminal case the jury cannot be required to accept a conclusion on an element. Option D is wrong because the ability to rebut does not cure a mandatory presumption; a rebuttable mandatory presumption that shifts the burden is still unconstitutional.

Final Answer Option: B
```
