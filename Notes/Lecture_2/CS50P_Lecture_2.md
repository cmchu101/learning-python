# CS50P — Week [2]: [Loops]

**Date watched:** [2026-04-22]
**Time spent (lecture + notes):** [3]

---

## 1. While Watching (minimal notes only)

Just jot concept names and questions. Do NOT transcribe. Do NOT pause to write full sentences.

**Concepts mentioned:**
- Loops
- While
- For
- +=/-=
- list []
- Code Design
- range()
- _
- print('something' * 3)
- Infinite Loops
- Continue/Break
- Return
- list index [0]
- len()
- Dict {}
- None
- Nested Loops

**Questions that came up:**
- When would we generally want to use a dictionary over a list?
- Can dictionaries store lists? 
- Can you find a dictionary's key based on an inputted value?

---

## 2. Blank Page Recall

Close the video and transcript. From memory only, answer: **What did I just learn?**

Aim for ~300-500 words. Gaps are the point — they show you what didn't stick.

[Write here without looking at anything]

This lecture covered new ways to store data and used loops alongside content we already learned about print to explore the fundamentals of use cases. In Python, from what I was able to discern from the lecture, there are two loops: For and While. The syntax in a for loop looks something like for i in x: do this i times. In a while loop, you need a counter to iterate through values for it to end; otherwise, it loops infinitely. The professor spoke of two ways in Python syntax to increment or decrement by 1, simply by writing += or -=. In terms of new data types lectured on, the professor went over lists [] and dictionaries (dict). Lists use regular brackets when storing information separated by commas, dictionaries use curly braces where there is a key associated with a value, where each key-value pair is linked by a colon, and each entry in the dictionary is separated by a comma. Lists can be iterated over by loops or by list indexing to find the exact entry you're looking for. Dictionaries: you need to provide a key to get the specific value associated with it. In addition, the professor went over continue/break. In the context of loops, continue essentially means just that, continues the loop. Break will break out of the loop if hit. The professor also went over range() and len(), I've forgotten what range() does off the top of my head. Regarding len(), it returns the length of the medium. For example, when used in the context of a list, it returns the list's length as an integer. In Python, _ denotes a variable that does not have any other use other than fulfilling the syntax needed to execute code. The professor gave an example of how it applies in a for loop. Lastly, nested loops in the context of the lecture were utilized to draw images utilizing print(). In terms of how a nested loop works, the best way I can describe it is that for each iteration of the outer loop, the inner loop runs x times.


---

## 3. Gap-Fill

Now open the transcript. Compare to what you wrote above. What did you miss?

**Things I missed or got wrong (in my own words, not copy-pasted):**
- I forgot to make a mention that every piece of data that is iterable, can use a loop.
-
-

---

## 4. Feynman Pass

Pick the single most important concept from the lecture. Explain it as if to a curious non-programmer. No jargon unless you define it first.

**Concept:** [Loops]

**Explanation:**
[Write 150-300 words in plain English. If you get stuck, you don't understand it yet — go back to the transcript, then try again here.]

Let's explain loops. In the programming language Python, there are two loops. The For loop and the While loop. What is a loop? A loop in programming is a construct that repeats indefinitely until a condition is met to stop it. For example, let's say I have a train with infinite fuel that runs on a circular track. Since the train has infinite fuel, it's safe to say it would loop around the track forever. This is called an infinite loop in programming terms since the train has no stopping conditions. If the train were to have only enough fuel to go around the track 100 times, the stopping condition here is the fuel, which can be measured by the number of times the track has been looped by the train. When applied in programming, instead of using track/fuel, we convert this logic into data to be iterated over, or, in some cases, into something that runs infinitely.

---

## 5. Problem Set Work

**Problems attempted:**
- [X] Problem 1: [camelCase]
- [X] Problem 2: [Coke Machine]
- [X] Problem 3: [Just setting up my twttr]
- [X] Problem 4: [Vanity Plates]
- [X] Problem 5: [Nutrition Facts]
**Got stuck on:**
- Vanity Plates / plates.py: Took me absolutely ever to pass some of the test cases, felt my current solution isn't the most optimal/cleanest. 

**How I got unstuck (own work / asked Claude for concept / checked docs):**
- Got unstuck via reading up on the python docs + stack overflow

---

## 6. Reflection

Short and honest. This becomes your personalized study guide over time.

**What was hard this lecture?**
It was hard to implement some of the loops in actual code on top of keeping track of whether the loop had an incrementing variable or the conditions that satisfy certain conditions of the problem.

**What did I keep getting wrong?**
Kept failing the same test cases multiple times, didn't take time to really think other than fixing a line here and there and re-running. I was able to get it after pausing and thinking things over.


**What pattern am I noticing about how I learn this material?**
I try run the code, fail test cases, figure out why cases are failing, run and repeat.


**One thing I want to remember for next time:**
If something breaks or fails, take your time and think about why that's happening instead of jumping straight back in.

---

## 7. Self-Check (before moving on)

Answer without looking at notes:

- [X] Can I explain the main concept aloud in one sentence?
- [X] Can I write a simple code example of this concept from memory?
- [X] Do I know when I would use this vs. something similar?
- [X] Is there anything I'm still fuzzy on? → If yes, list it:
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
range(n) generates 0 to n-1. range(a, b) generates a to b-1. range(a, b, step) adds a step. Memorize this.
continue skips the rest of the current loop iteration. break exits the loop entirely. Different things.
Use abs() for absolute value, not string manipulation to remove minus signs. Right tool for the job.
enumerate() gives you both index and value in a loop. Use it instead of manual counters.
For loop: i takes the value of each item, it's not a counter. for fruit in fruits means fruit IS each fruit, not a number.