# CS50P — Week [3]: [Week 3 Exceptions]

**Date watched:** [YYYY-MM-DD]
**Time spent (lecture + notes):** [3]

---

## 1. While Watching (minimal notes only)

Just jot concept names and questions. Do NOT transcribe. Do NOT pause to write full sentences.

**Concepts mentioned:**
- Syntax Error
- Undetermined String Error
- ValueError
- try
- except
- NameError
- pass

**Questions that came up:**
- I found I had questions on try/except use cases, couldn't you fulfill the same function when using conditionals like if/else or match casing? 
- Best way to apply try/except, although the lecture went into one example in-depth, I still felt a bit uncertain in implementing and would've liked to see more examples.
- Forgot direct definitions/meaning of what value error/name errors are, a bit hazy.

---

## 2. Blank Page Recall

Close the video and transcript. From memory only, answer: **What did I just learn?**

Aim for ~300-500 words. Gaps are the point — they show you what didn't stick.

[Write here without looking at anything]

This lecture was shorter than the previous ones, but, in essence, it focused on ways we can handle errors. Specifically, the professor mentioned by name syntax errors, value errors, an undetermined string lateral error, and a name error. A syntax error is thrown when improperly written code is executed, in essence, when something within the code is incorrectly written or syntactically incorrect. A value error is thrown when an improper value is attempted to be passed to something expecting another value (at least, that's what I remember; could be wrong). Name error, I am a bit unsure about its specific applications. I would assume it's an error thrown when something is named incorrectly when it's called, like a misnamed variable or function, but I think that is incorrect. Lastly, an undetermined string error is exactly what it sounds like: an error thrown when a string is expected but something else is passed in (at least, that's what I think; I'm unsure of the exact definition). Next, the professor covered try, except, and pass statements. Try/except blocks are used together to catch edge cases or faulty input that could cause an error. In execution, the try statement checks whether a line or two of code is valid or takes in the correct initial input, and except statements catch any inputs that are not intended, allowing separate code to handle how the error displays to the user. Except could utilize pass, which, if an error is thrown, instead of directly notifying or taking action, allows the code to basically skip back into the main loop if using one, or throw no message at all. Correct code design when using try and except statements generally limits the code in either statement to one or two lines, per the professor's recommendation. Try and except can, or rather should, be used in conjunction for identifying and handling errors such as those mentioned previously.


---

## 3. Gap-Fill

Now open the transcript. Compare to what you wrote above. What did you miss?

**Things I missed or got wrong (in my own words, not copy-pasted):**
- Value Error refears to a value inputted that your code does not anticipate/is accepted
- Name Error refers to the value of some variable that someone has inputted incorrectly (per professor's definition)
- Try and Except can catch a lot of error types except for syntax errors
- Try - when you want to do; Except - When you want to catch if something goes wrong/is shouldn't be


---

## 4. Feynman Pass

Pick the single most important concept from the lecture. Explain it as if to a curious non-programmer. No jargon unless you define it first.

**Concept:** [Try/Except Statements]

**Explanation:**
[Write 150-300 words in plain English. If you get stuck, you don't understand it yet — go back to the transcript, then try again here.]

Try and except statements are very powerful ways to catch and handle errors, specifically name and value errors, when some data or value isn't an acceptable input, and internal name errors, when a variable is used incorrectly. This is pretty in-depth, so let's make an analogy. Let's say you wanted to order a Coke from a soda vending machine. The vending machine only accepts quarters or 1-dollar bills. If someone were to try to pay with nickels, the vending machine is "trying" to see if what was inserted was a quarter or a dollar; the exception catch was that a bunch of nickels was inserted into the coin slot. The output is generally that the vending machine spits out the nickels and continues to display the Coke cost until it's paid down with dollars or quarters. In summary, the try is the vending machine waiting for a valid payment method, and the except catches anything that isn't a valid payment method and returns whatever was inserted.


---

## 5. Problem Set Work

**Problems attempted:**
- [ ] Problem 1: [name]
- [ ] Problem 2: [name]
- [ ] Problem 3: [name]
- [ ] Problem 4: [name]

**Got stuck on:**
-

**How I got unstuck (own work / asked Claude for concept / checked docs):**
-

---

## 6. Reflection

Short and honest. This becomes your personalized study guide over time.

**What was hard this lecture?**


**What did I keep getting wrong?**


**What pattern am I noticing about how I learn this material?**


**One thing I want to remember for next time:**


---

## 7. Self-Check (before moving on)

Answer without looking at notes:

- [ ] Can I explain the main concept aloud in one sentence?
- [ ] Can I write a simple code example of this concept from memory?
- [ ] Do I know when I would use this vs. something similar?
- [ ] Is there anything I'm still fuzzy on? → If yes, list it:
    -

---

## 8. Send to Claude for Review

Before posting to Claude, make sure you have:
- [ ] Your gap-fill notes (Section 3)
- [ ] Your Feynman explanation (Section 4)
- [ ] Your problem set code (paste into chat)
- [ ] Your fuzzy points (Section 7)

**Prompt to use:**

> "Here are my notes and code for CS50P Week [X]. Please audit my understanding — correct misunderstandings, quiz me on anything I glossed over, and review my code like a senior engineer would. Don't rewrite it, tell me what's wrong with it."

---

## Add to `lessons.md` (running file)

After this lecture, add 1-3 bullet points to your repo's `lessons.md` file — things you got wrong or struggled with that you want to remember. Over time this becomes your most valuable study artifact.

**New entries for lessons.md:**
-
-
