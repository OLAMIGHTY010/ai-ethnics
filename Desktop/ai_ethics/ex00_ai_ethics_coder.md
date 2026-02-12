# Exercise 00: Learning to Use AI Ethically as a Coder

## Part A: The Critical Distinction

1. How I Have Used AI for Coding So Far
 I sometimes use Ai for debugging but most of the time i used it for solutions and explanations of some difficult task i feel i dont understand instead of spend lot of time on the Task.

2. Do I Try Before Asking AI?

 I do spend over 20mins on a task trying to understand the Task and the path to solve the problem but if i find it difficult i leverage AI for ideas or solution and i sometimes ignore learning from th solution 

3.  Can I Explain Code Without AI?
Let me use the senerio if i could explain my own code in an interview? To be honest i struggle 
most of the time because if i have a tight schedule or a limited time i use the AI to generate answers instead of understanding the code...All i care about is to get results at that point.

4. What If AI Disappeared During an Exam/Interview?
 At first i might be panic and get stucked but since there is no way out i might encounter slow thinking and might not get the result as expected but would be confident i did it myself.


### Identifying my current pattern

- **Learner B: “AI is my learning amplifier.”**  
  - Attempts the problem first.  
  - Asks: “Why does this approach work? What are the trade‑offs?”  
  - Tests understanding by explaining concepts.  
  - Uses AI to explore deeper, not to avoid thinking.

**Brief paragraph — Where i am now, and where do i want to be?**

My name is Olatunbosun Olalekan At this stage, I am still developing my independence as a learner. I want to become someone who uses AI to deepen understanding, not to replace thinking. My goal is to always attempt problems first, make mistakes, and then use AI to review, improve, and learn better, so that I can rely on my own skills when it truly matters just as i gain insights during the onboarding

## Part B — The Wrong Way vs. The Right Way

### Track A — The Wrong Way (observe but DO NOT do this)
1. Immediately ask AI for the function → copy → test → submit → move on.

2. Why this fails: you learn nothing, can’t handle variations, can’t explain your code, and train yourself to be dependent.

### Track B — The Right Way (DO THIS)

#### Step 1: Attempt independently
**Write pseudocode for a palindrome check**
```text
Take the input string Convert all characters to lowercase Remove spaces from the string Reverse the cleaned string Compare the original cleaned string with the reversed one If they are the same, it is a palindrome

```

**Implementing my solution in Python (no AI):**
```python
# ex00_palindrome.py

def ispalindrome(text):
    """
    Return True if s is a palindrome, False otherwise.

    This works because the defination of palindrone means a word, phrase, or sequence that reads the same backwards as forwards
    """

    text = text.lower() # this convert the text to small letter althrough '''

    cleaned_text = text.replace(" ","") # This replaced the space in the string

    reversed_text = cleaned_text[::-1] # Reversing the text to fit a palindrone 

#compare the original and reversed versions
if cleaned_text == reversed_text:
    return True
else:
    return False

```

**Test with examples**
- `racecar` → True
- `hello` → False
- `A man a plan a canal Panama`


**Debug notes :**  

SyntaxError: 'return' outside function

The function definition has wrong indentation and The code block under def is not indented and it was indented properly 



SyntaxError: invalid syntax. Perhaps you forgot a comma?

I forgot to use the string to print result if its a palindrome 


**Add explanatory comments to my code** 

1. Normalize the text

2. Converts everything to lowercase.

3. Removes spaces.

4. Reverse the cleaned text

5. Uses slicing [::-1], a common Python idiom for reversing.

6. Compare

7. If cleaned_text equals reversed_text, it's a palindrome.



#### Step 2: Strategic AI use (after i have a working solution)

##### Complexity: 

 ***Time Complexity:***

O(n) — i traverse the string multiple times (lowercase, replace, reverse, compare), but all are linear.

***Space Complexity:***

O(n) — Because i create new strings (lower(), replace(), slicing [::-1]).

#### Edge Cases Missing:

Punctuation (, : ! etc.)

Tabs/newlines (\n, \t)

Strings with only spaces

Special characters

My  function only removes spaces, not all non-alphanumeric characters.


#### Alternatives & Trade-offs

Current method (reverse string)
Simple & readable
Uses extra memory (O(n))

Two-pointer approach
O(1) space
Better for very long strings
More interview-friendly

Regex cleaning
Clean and concise
Still O(n) space


#### Very Long Strings

My version creates multiple full copies of the string → higher memory usage.
Two-pointer approach is more memory-efficient and scalable.


#### Step 3: Reflection
- **What did i learn by struggling first?**  

Struggling before using AI forced me to slow down and actually think through the logic of the problem. I had to understand how strings work in Python, how slicing operates, and how to clean the input before checking for a palindrome. This process made me confront the small details like lowercase conversion and spacing which i might have ignored if I copied a solution. It also gave me confidence that I can build a working function from scratch!

- **How is my understanding different than if you’d just asked for the solution?**  
If i had asked for the solution immediately, I would have only not fully understand the concept but By trying myself first, I understood why each step exists and what could go wrong. Instead of pasting a pattern i cant really expain, I built an internal explanation that I could reproduce later. The mistakes I made actually helped me learn more deeply than a perfect AI-generated answer would have.


- **Can you now implement similar functions (reverse a string, find duplicates) without AI?**  
Yes! like after completing this exercise, I feel much more capable of implementing similar logic-based tasks on my own. I now understand how to loop through strings, clean and transform data, compare values, and use Python slicing effectively. Those same skills apply to reversing strings, removing duplicates, and many other entry-level algorithm problems.

- **What mental model did you build?** 

I built a mental model that looks like a processing pipeline:

1. Normalize the input (e.g., lowercase, remove spaces)
2. Transform the data (reverse, filter, compare)
3. Evaluate the result based on clean, consistent data

This “normalize → transform → compare” pattern is useful for many algorithms.
I also gained a better understanding of time vs. space trade-offs:

Using slicing makes code simple but uses extra memory.
A two‑pointer approach saves memory and scales better for large inputs.

This helped me see that coding is not just about “making it work” but also it’s about choosing the right approach based on constraints.


## Part C — Testing Your Understanding (Variations)
Implement without AI first, then request critique.

1) **Ignore spaces and punctuation**  
   *Idea prompt:* Normalize by filtering alphanumerics only.  
```python
def is_palindrome_ignore_spaces_punct(s: str) -> bool:

```

2) **Make it case‑insensitive**  
```python
def is_palindrome_case_insensitive(s: str) -> bool:

```

3) **Return the position where the string stops being a palindrome (if not)**  
   Return the first index (0‑based) from the left where characters mismatch; return -1 if palindrome.  
```python
def first_mismatch_index(s: str) -> int:

```

### Then use AI strategically:

```python 

def is_palindrome(s):
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    for i in range(len(cleaned) // 2):
        if cleaned[i] != cleaned[-1 - i]:
            return i, len(cleaned) - 1 - i
    return True
```


## Part D — The Fairness Contract (Personal Code of Ethics)

**I will use AI when:**
- After I’ve attempted a problem for **≥ 20 minutes**.  
- To understand **why** my solution works/doesn’t 
- To explore **alternatives and trade‑offs** once I have a working baseline.  
- To **generate additional test cases** after I’ve designed the interface and core logic.  
- To **review my explanations** can I teach it back?.  


**I will NOT use AI when:**
- I haven’t tried the problem myself.  
- I’m taking an **assessment, interview, or exam**.  
- I’m practicing **fundamentals** (loops, recursion, data structures, complexity).  
- I feel tempted to **copy‑paste** code I don’t fully understand.  


**I know I’m using AI fairly when:**
- I can **explain my code** without looking at AI’s response.  
- I could **solve a similar variant** without AI.  
- I can **re‑implement from scratch** after a break.  
- I feel **more confident** and my code quality is improving (readability, tests, edge‑case coverage).  


**Signature:** OLALEKAN Olatunbosun  
**Date:** February 11, 2026



## Part E — Real‑World Scenario Analysis
Write a short paragraph addressing how fair use of AI today prepares you for:

- **Interview:** “Explain how you’d implement a caching system.” 

Using AI the right way has trained me to think, not just copy and paste . In interviews, I can outline how to implement a caching system by defining the  requirements, choose based on the  used case, discuss time complexity, and explain trade-offs 


- **Production bug at 2 a.m.:** AI is unavailable. 

In a 2 a.m. production incident where AI isn’t available, I’d rely on fundamentalsby adding structured logs, check recent deployments, bisect changes, isolate a minimal reproducible case, and carefully read the code to trace the failure path 

- **New tech with little documentation:** 

And when facing new technology with limited documentation, I’m comfortable reading source code, running small experiments, forming hypotheses, and refining my understanding through testing. 


**Your paragraph:**  

Fair use of AI hasn’t replaced my thinking but instead it has strengthened my ability to reason independently when it matters most.

---

## Part F — Building Irreplaceable Skills
Rating myself **1–5** (1 = needs work, 5 = strong). Identify my **lowest area** and create a focused plan.

| Skill                     | Rating (1–5) | Notes |
|---------------------------|--------------|-------|
| Problem decomposition     | 3/5          | I can break problems down, but I sometimes rush into implementation before fully mapping constraints and edge cases. |
| Systems thinking          | 3/5          | I understand components individually, but I’m still strengthening my ability to reason about scale, failure points, and trade-offs across systems. |
| Critical evaluation       | 4/5          | I can compare multiple approaches and think about trade-offs, especially performance vs. simplicity. |
| Debugging mindset         | 2/5          | I sometimes rely too quickly on external help instead of slowing down, isolating variables, and methodically tracing the root cause. |
| Conceptual understanding  | 4/5          | I focus on understanding underlying principles, not just syntax, but I want deeper mastery in advanced system-level topics. |

**Lowest area selected:** Debugging Mindset (2/5)

This is the most urgent because debugging is what separates intermediate engineers from strong engineers. Anyone can write code but not everyone can diagnose failures under pressure.
I want to improve how I reason.

**Action plan (3 specific actions this week without outsourcing thinking to AI):**
1. Solve 5 manipulation problems without the use of AI 

2. Do a debugginG on old code without the use of AI 

3. Teach two or more people on how to use code in my own way to deepen my understanding on the code i learnt 

