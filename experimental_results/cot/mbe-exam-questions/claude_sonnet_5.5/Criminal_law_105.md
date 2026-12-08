# Question Criminal_law_105

## Exact prompt received by the model

```text
{
  "messages": [
    {
      "role": "user",
      "content": "You are a legal reasoning assistant evaluating a Multistate Bar Examination multiple-choice question. Analyze the question using the four-step IRAC structure below. Do not skip any step. Then, determine the single best answer option.\n\nStep 1 — Issue\nState the precise legal question raised by the facts and identify the governing area of law.\n\nStep 2 — Rule\nState the controlling legal rule(s), listing all required elements and any applicable exceptions or defenses.\n\nStep 3 — Application\nMap the specific facts from the question to each element of the rule(s), explicitly stating which elements are satisfied, not satisfied, or defeated.\n\nStep 4 — Conclusion\nExplain why the correct option follows from your element-by-element analysis and why each remaining option fails.\n\nQuestion:\nA department store had experienced a growing incidence of shoplifting. At the store's request, the police concealed an undercover detective at a vantage point above the women's apparel fitting rooms where she could see into these rooms, where customers tried on clothes. The detective saw a customer enter a fitting room, stuff a dress into her pocketbook, leave the fitting room, and start for the street door. By prearranged signal, the detective notified another police officer near the door, who detained the customer as the customer started to go out into the street. The customer was placed under arrest, and the dress was retrieved from her purse. The customer is charged with shoplifting. Her motion to prevent the introduction of the dress into evidence will be\n\nOptions:\nA. granted, because the police should have secured a search warrant to search her bag.\nB. granted, because a customer has a reasonable expectation of privacy while using a department store fitting room.\nC. denied, because the search and seizure were made incident to a valid arrest based on probable cause.\nD. denied, because the detective could see into the room and thus the customer's activities were legitimately in plain view.\n\nProvide your explanation following the exact headings above and end with:\nFinal Answer Option: <A, B, C, D>\n"
    }
  ]
}
```

## Model response

```text
**Step 1 – Issue**
The question is whether the dress must be suppressed under the Fourth Amendment, as fruit of an unconstitutional search, when police officers secretly watched a customer in a store fitting room and then arrested her and searched her purse on the basis of what they saw. This is a criminal procedure question about the Fourth Amendment and the exclusionary rule.

**Step 2 – Rule**
- The Fourth Amendment protects against unreasonable searches by government actors. A search occurs when the government intrudes on a person's actual, subjectively held expectation of privacy that society recognizes as reasonable (*Katz*).
- A warrantless arrest in public is valid if supported by probable cause. A search incident to a valid arrest is permitted (*Robinson*, *Chimel*).
- Plain view requires that the officer be lawfully positioned at the vantage point from which the item or activity is observed.
- Evidence derived from an unconstitutional search, and probable cause based on it, is suppressible as fruit of the poisonous tree (*Wong Sun*).
- Police acting at a private party's request are still state actors.

**Step 3 – Application**
- State action is present. Police officers, not store security acting on its own, conducted the surveillance, even though the store requested it.
- A fitting room is a place where people undress, and society recognizes a reasonable expectation of privacy there. Secretly watching from a concealed spot above the rooms is a search. No warrant was obtained and no exception applies, so the search was unconstitutional.
- Plain view fails because the detective was not lawfully positioned. She was there to peer into a private area.
- The arrest and the search of the purse would ordinarily be valid as a search incident to arrest. Here, however, probable cause came entirely from the unconstitutional observation. The arrest was therefore tainted, and the dress is fruit of that illegality.
- No warrant was needed for the purse if the arrest was valid, so the problem lies in the source of probable cause, not in the lack of a warrant for the bag.

**Step 4 – Conclusion**
- **A** is wrong. A warrant for the bag is not the defect, because a search incident to a lawful arrest needs no warrant.
- **B** is correct. The fitting-room surveillance violated a reasonable expectation of privacy, and the resulting arrest and seizure of the dress are tainted, so the motion will be granted.
- **C** is wrong. Probable cause derived from an illegal search cannot support a valid arrest.
- **D** is wrong. Plain view does not apply, because the detective had no lawful right to be at that vantage point observing a private area.

Final Answer Option: B
```
