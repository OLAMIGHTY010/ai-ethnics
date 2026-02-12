
## Exercise 1: Understanding AI Bias
**(Gender, Nationality, Profession Bias)**


## Part A — Build Your Foundation (No AI Used)

### **Bias Example:**  
A resume screening model ranks male candidates higher for engineering roles than equally qualified female candidates.  
It also tends to prefer applicants with Western sounding names over candidates with African or Middle Eastern names.

### **Why This Bias May Exist:**  
Historically, tech and engineering fields have been dominated by men.  
If the training data contains more male engineers, the model learns the pattern:  
“male name is  more likely to be an engineer.”

Similarly, if dataset examples mostly come from Western companies, Western names may appear more often in “successful applicant” samples, causing the model to assume those names are the “default.”

### **One Mitigation Strategy:**  
Perform **balanced data sampling**:  
- Ensure equal representation of genders  
- Normalize name/nationality diversity  
- Remove or mask sensitive attributes like names, pronouns before training  

### **Why struggle first:**  
Thinking through this myself helped me understand how models absorb historical inequalities rather than inventing them.


## Part B — Strategic AI Use

### Prompt I asked:
> “My example: a hiring model favors male applicants and Western names.  
> I think the bias exists due to imbalanced historical hiring data.  
> My mitigation: balance the dataset and mask sensitive fields.  
> What else might cause this bias?”

**AI's additional insights:**  
- Human annotators may label female career gaps (e.g., maternity leave) more negatively.  
- Word embeddings (like “programmer → man”, “nurse → woman”) can reinforce stereotypes from text corpora.  
- Profession‑related language such as “assertive,” “driven,” or “dominant” may correlate unevenly with gender-coded language, affecting the model.

### Edge‑Case Exploration Prompt:
> “What happens if this bias appears in healthcare, hiring, or criminal justice?”

**My initial thoughts:**
- **Healthcare:** Women’s symptoms might be dismissed more often.  
- **Hiring:** Qualified candidates from underrepresented groups receive fewer callbacks.  
- **Criminal justice:** Names or demographic clues could influence risk scores.

**AI’s amplification:**  
- Healthcare models might misdiagnose women due to biased training data.  
- Hiring systems could create large‑scale inequality by filtering diverse talent.  
- Criminal justice tools might unfairly escalate “risk” for certain nationalities or backgrounds.


## Part C — Critical Reflection

**% completed before using AI:**  
About 65%.

**Did AI replace or amplify my thinking?**  
AI amplified it — I identified the core example and reasoning, and AI helped broaden the systemic factors.

**Could I explain this without AI?**  
Yes. After doing the first part independently, I can clearly describe how training data reflects societal patterns.

**What did I contribute that AI couldn’t?**  
The specific bias scenario, my reasoning based on personal context, and the human experience behind why the bias matters.
```