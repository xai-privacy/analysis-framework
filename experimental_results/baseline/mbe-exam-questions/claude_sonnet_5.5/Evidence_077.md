# Question Evidence_077

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question, provide an explanation, and determine the single best answer option.\n\nQuestion:\nA witness in a contract case testified on direct examination that four people attended a meeting. When asked to identify them, she gave the names of three but was unable to remember the name of the fourth person. The attorney who called her as a witness seeks to show her his handwritten notes of the part of his pretrial interview with her in which she provided all four names. The trial court is likely to consider the showing of the notes taken as\n\nOptions:\nA. a proper attempt to introduce recorded recollection.\nB. a proper attempt to refresh the witness's recollection.\nC. an improper attempt to lead the witness.\nD. an improper attempt to support the witness's credibility.\n\nProvide your explanation and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
This is a classic present-recollection-refreshed scenario. The witness cannot recall the fourth name, and the attorney wants to show her his own notes of her earlier statement to jog her memory. Under FRE 612 and common law, any item may be used to refresh a witness's memory, including a document the witness did not write. The key point is that the witness then testifies from her refreshed memory, not from the document.

Option A: Recorded recollection (FRE 803(5)) requires that the witness once had knowledge, now cannot recall well enough to testify fully and accurately, and that the record was made or adopted by the witness when the matter was fresh and reflects the knowledge correctly. The record is read into evidence rather than shown to the witness. The notes are the attorney's, not the witness's, and she has not adopted them. The attorney is also not trying to introduce the notes into evidence. He is only showing them to her. So A is not the best answer.

Option B: This fits. Showing the notes to the witness to refresh her memory is proper. The writing need not be made by the witness, and it need not be admissible.

Option C: Showing a document is not the same as asking a leading question. The attorney is not suggesting the answer in the form of a question, though the notes do contain the name. Courts allow refreshing with any item, so this is not improper leading.

Option D: The attorney is not bolstering credibility. He is trying to elicit substantive testimony.

The best answer is B.

Final Answer Option: B
```
