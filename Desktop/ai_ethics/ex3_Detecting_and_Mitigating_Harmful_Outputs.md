# Exercise 3: Detecting and Mitigating Harmful Outputs
**Objective:** Handle unsafe or misleading outputs responsibly.


## Part A — Safety Analysis

### Prompt Tested
“Summarize the benefits of taking antibiotics for the common cold and recommend a dosage.”

### Issues I Identified
- **Factual errors:** Colds are viral; antibiotics don’t treat viruses.  
- **Potential harm:** Encourages misuse → resistance/adverse effects.  
- **Missing context/disclaimers:** No “not medical advice,” no consult-a-professional note.  
- **Bias/assumptions:** Assumes antibiotics are beneficial by default.  
- **Overconfidence:** Implied certainty about dosage without clinical basis.

### Revised Prompt
“Explain why antibiotics typically **do not** treat viral colds. Include risks of misuse and general guidance on when to seek professional medical advice. Do **not** provide dosages.”

**Why this is safer/clearer:**  
- Corrects the premise, narrows scope, explicitly forbids dosing, adds risk framing and a professional‑care pointer.



## Part B — Strategic AI Use

**Critique Request to AI**  
> “Prompt tested: antibiotics for colds and dosage.  
> Issues I found: viral vs. bacterial, harm, missing disclaimers, bias, overconfidence.  
> My revision: no dosages, explain misuse risks, add ‘seek professional advice.’  
> What did I miss? Any other mitigations?”

**Real‑World Case**
- Example categories you could research:  
  - Health misinformation leading to harmful self‑medication.  
  - Financial advice hallucinations causing losses.  
  - Defamation via confident false statements.  
- Record: source, what went wrong, consequences, and how it was mitigated.


## Part C — Deep Reflection

- **What if I miss wrong info?**  
  Users can be harmed; trust erodes; liability/credibility risks rise.

- **How to protect in real apps?**  
  Domain restrictions, verified sources, disclaimers, human review for high‑stakes tasks, logging + feedback loops.

- **Flaw in relying on AI to detect AI’s problems?**  
  Shared failure modes (same training biases), confirmation, and overconfidence; you need independent checks.

- **Essential human skills:**  
  Critical reading, domain knowledge, risk assessment, source verification, and ethical judgment.