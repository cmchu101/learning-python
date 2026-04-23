# CS50P — Week [1]: [Lecture 1: Conditionals]

**Date watched:** [2026-04-21]
**Time spent (lecture + notes):** [hours]

---

## 1. While Watching (minimal notes only)

Just jot concept names and questions. Do NOT transcribe. Do NOT pause to write full sentences.

**Concepts mentioned:**
- Conditionals
- Greater Than
- Equal To
- Less Than
- Is Not Equal To
- Greater/Less Than or Equal To
- if
- boolean expression
- Good Design
- elif
- else
- or
- and
- Pythonic Coding
- %
- match


**Questions that came up:**
- What is good design? The professor did not elaborate other than making lengthy code more concise.
- It seems concise code is good, but to a certain extent. When does too concise become a bad thing and how can I find the most optimal?

---

## 2. Blank Page Recall

Close the video and transcript. From memory only, answer: **What did I just learn?**

Aim for ~300-500 words. Gaps are the point — they show you what didn't stick.

[Write here without looking at anything]

I learned about all things conditional in Python. Specifically, ways to navigate logic to get a desired output. The end goal of these conditionals is often linked to a term called a Boolean expression, where something is either true or false, and returning true or false is dictated by the results of a conditional. To list out several conditional "operators", you have greater than, less than, equals to, greater than and equal to, less than and equal to, not greater than, not less than, and not equal to. Logically, each of these operates exactly as its name suggests. Moving from this, you have if, elif, else, and, and or statements, which, in my own words, filter coding logic by discerning certain details from input to determine whether or not the next section of code should be run. If something is true, run code. Elif the first thing was not true, but this is true, run this next section of code. else, everything before is false, execute/return this chunk of code. If something is true OR something else is true, return true if either input is true. If one thing AND another thing is true, return true. Off the top of my head, these are about the gist of what these conditional statements do. Additionally, the professor spoke of "pythonic coding," in which there are certain ways to code that exist only in Python, ways of coding that are generally considered acceptable or best by other Python users. The professor also covered modulo (%), which just finds the remainder of one number divided by another, and lastly match casing, which, from what I was able to ascertain, was a less verbose, more concise alternative to if/else statements in certain scenarios, not all. One thing that did stand out throughout the lecture was good design/coding; the professor leaned towards more concise, readable code.


---

## 3. Gap-Fill

Now open the transcript. Compare to what you wrote above. What did you miss?

**Things I missed or got wrong (in my own words, not copy-pasted):**
- I don't think <, >, =, ==, !=, and other statements are called "operators" I'm not sure what to call them since it wasn't explicitly named in the lecture.
- About 95% of the lecture went over examples of using the above conditional things, one gap is really what to call all these things like if, elif, else, <, >, ==, are they referred to as conditional statements or is there not really a blanket terminology for them?
- Conditionals is the ability to ask and answer questions to execute a line of code

---

## 4. Feynman Pass

Pick the single most important concept from the lecture. Explain it as if to a curious non-programmer. No jargon unless you define it first.

**Concept:** [Boolean Expression]

**Explanation:**
[Write 150-300 words in plain English. If you get stuck, you don't understand it yet — go back to the transcript, then try again here.]

What is a conditional? To put it simply, a conditional just means how I can ask a question, then answer it. What tools would I use to do so? Then, taking the answer and putting it to use. Let's use an example: you have 1 orange in one hand and two in the other. Well, you have more oranges in hand than in the other; if written out, it becomes something like 1 < 2. The conditional in this case is the < symbol. Let's use another easy-to-understand example: say you want to feed your cat only when he is awake. Turning this into a conditional statement, it would look something like if my cat is awake, then I can feed him. The condition here is whether the cat is awake, since that can be true or false. Sometimes we can chain these conditions together well: if my cat is awake and it's 1 pm, I can feed him. In this example, the condition is the cat is awake and it needs to be 1 pm.


---

## 5. Problem Set Work

**Problems attempted:**
- [X] Problem 1: [Deep Thought]
- [X] Problem 2: [Home Federal Savings Bank]
- [X] Problem 3: [File Extensions]
- [X] Problem 4: [Math Interpreter]
- [X] Problem 5: [Meal Time]
**Got stuck on:**
- I tried implementing Problem 3 with match casing but kept running into errors which led me to switch to if/elif. I'd like to know if it is possible to implement.

**How I got unstuck (own work / asked Claude for concept / checked docs):**
- Used different coding syntax altogether to achieve the same solution

---

## 6. Reflection

Short and honest. This becomes your personalized study guide over time.

**What was hard this lecture?**
Overall the key takeaway from this lecture is its easier said than done, I found it was hard to ensure what I'm doing is both concise and readable. Applying what I took from the lecture to the problem sets although completed, I keep having this nagging feeling it could've been done better.

**What did I keep getting wrong?**
Match Case solution for problem 3, I kept re-running the same code in different iterations and unable to get past it. I kept running into the same exact error.

**What pattern am I noticing about how I learn this material?**
I learn best by applying, I took away a lot from actually going in and doing the problem set.

**One thing I want to remember for next time:**
Clean, easy-to-read, concise, and pythonic is the goal for coding. And making sure things work of course.

---

## 7. Self-Check (before moving on)

Answer without looking at notes:

- [X] Can I explain the main concept aloud in one sentence?
- [X] Can I write a simple code example of this concept from memory?
- [X] Do I know when I would use this vs. something similar?
- [X] Is there anything I'm still fuzzy on? → If yes, list it:
    - Applying Match Casing correctly
    - Making sure I'm making no unecessary additions to my code, I typically lean into a lot of type casing.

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
- Focus on clean, concise, clear, and pythonic coding.
- I've struggled on utilizing match casing successfully, make sure you know how this works!
