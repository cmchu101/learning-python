# CS50P — Week [5]: [Unit Tests]

**Date watched:** [2026-27-04]
**Time spent (lecture + notes):** [hours]

---

## 1. While Watching (minimal notes only)

Just jot concept names and questions. Do NOT transcribe. Do NOT pause to write full sentences.

**Concepts mentioned:**
- Unit Tests
- if __name__ == "__main__":
- assert
- assertionError
- pytest
- packages
- __init__.py


**Questions that came up:**
- This was a rather short demonstrative lecture with few talking points. The one question I had is, does using unit tests detract from my overall problem solving abilities, in a coding interview will they value me pulling out pytest to test something that's broken?

---

## 2. Blank Page Recall

Close the video and transcript. From memory only, answer: **What did I just learn?**

Aim for ~300-500 words. Gaps are the point — they show you what didn't stick.

[Write here without looking at anything]

Much of this lecture focused on in-depth, hands-on examples of using pytest. I'll go through each concept one by one first, then discuss the intricacies and functions pytest provides when programming projects. Unit Tests are a way for programmers to test code in bulk to ensure it works and to identify any edge-case errors we have not yet accounted for. If __name__ == "__main__": from what I recall, it prevents external files or programs from running main() if using the file strictly for function calls or as an import. Assert is a new way to tell the program, or in this case, assert that something is true; if false, it returns an assertionError, which means something is invalid or went wrong during testing. Pytest is a 3rd-party library which allows programmers to test their code. The library handles much of the initial setup and execution of tests, saving the programmer time during testing. Packages and their definition still remain the same as the previous lecture it was covered in, but in the case of pytest, users can create their own folders containing different files for different unit tests and declare that folder as a testing package for pytest to see and execute on so long as the folder contains __init__.py. As far as I'm aware, __init__.py is just an empty file that initializes the folder it's in for pytest; otherwise, I'm a bit unsure of its usage. In terms of how pytest is used, the professor shows how to create separate test files and encourages separating testing functions by what each test. This allows the user to clearly see which tests are for what and overall forces good program design. One thing to mention is that pytest may help a programmer identify where a problem or bug is occurring, but it does not explicitly tell them what went wrong.


---

## 3. Gap-Fill

Now open the transcript. Compare to what you wrote above. What did you miss?

**Things I missed or got wrong (in my own words, not copy-pasted):**
- Specifically __init__.py is just a visual indicator for python to treat a folder as a package, not necessarily just for pytest but in general.
-
-

---

## 4. Feynman Pass

Pick the single most important concept from the lecture. Explain it as if to a curious non-programmer. No jargon unless you define it first.

**Concept:** [Unit Tests]

**Explanation:**
[Write 150-300 words in plain English. If you get stuck, you don't understand it yet — go back to the transcript, then try again here.]

Much of this lecture covers unit tests as its broad scope, with more specific terminology for implementing them, specifically using 3rd-party libraries like CS50 or pytest to run our tests for us. But in simple terms, what is unit testing in programming? Think of it this way: if I built a car from scratch and wanted to test if each component worked, without unit testing, I'd have to test everything by hand. Specifically, checking the tires individually, each door individually, etc. The alternative would be to send my newly created car to a factory that specializes in bulk testing using robotics. I inform the factory of what needs to be tested and specify how each component is supposed to work. They test everything at once for me and provide a report on what works as intended and what's broken. In this case, the factory is where my unit tests occur.


---

## 5. Problem Set Work

**Problems attempted:**
- [X] Problem 1: [Fuel Gauge]
- [X] Problem 2: [Felipe’s Taqueria]
- [X] Problem 3: [Grocery List]
- [X] Problem 4: [Outdated]

**Got stuck on:**
- 
- 

**How I got unstuck (own work / asked Claude for concept / checked docs):**
- I got to the point of where my code works, but through sheer brute force from what it feels like. A mix of Google, Stack Overflow, Python Docs, GeeksForGeeks helped a lot in figuring out how to do things.
- Used the above resources to figure out how to print/add to dictionaries, f string formatting modifiers, try/except examples and clarification, error types for except, and ruminating on what's the best design

---

## 6. Reflection

Short and honest. This becomes your personalized study guide over time.

**What was hard this lecture?**
Truly applying try and except to the actual problem sets were a big challenge since my mind kept defaulting to If/Else statement in place of try/except when they serve two separate purposes.

**What did I keep getting wrong?**
Utilizing Try/Except in the way its supposed to be utilized.   

**What pattern am I noticing about how I learn this material?**
This was the biggest struggle yet, and I liked how it was hard, and how I was eventually able to figure things out. If I didn't know how to do something syntactically I relied on Google/Docs/Examples rather than plugging things straight into AI or getting the answer online.
Eventually I was able to grasp it, still feel a bit shaky on application.

**One thing I want to remember for next time:**
Takes things slow, instead of diving head first really understand what it is you're trying to apply.

---

## 7. Self-Check (before moving on)

Answer without looking at notes:

- [X] Can I explain the main concept aloud in one sentence?
- [X] Can I write a simple code example of this concept from memory?
- [X] Do I know when I would use this vs. something similar?
- [X] Is there anything I'm still fuzzy on? → If yes, list it:
    - 
    - 
    - 

---

## 8. Send to Claude for Review

Before posting to Claude, make sure you have:
- [X] Your gap-fill notes (Section 3)
- [X] Your Feynman explanation (Section 4)
- [X] Your problem set code (paste into chat)
- [X] Your fuzzy points (Section 7)

**Prompt to use:**

> "Here are my notes and code for CS50P Week [X]. Please audit my understanding — correct misunderstandings, quiz me on anything I glossed over, and review my code like a senior engineer would. Don't rewrite it, tell me what's wrong with it."

---

## Add to `lessons.md` (running file)

After this lecture, add 1-3 bullet points to your repo's `lessons.md` file — things you got wrong or struggled with that you want to remember. Over time this becomes your most valuable study artifact.

**New entries for lessons.md:**
-
-
