# CS50P — Week [4]: [Libraries]

**Date watched:** [2026-04-25]
**Time spent (lecture + notes):** [hours]

---

## 1. While Watching (minimal notes only)

Just jot concept names and questions. Do NOT transcribe. Do NOT pause to write full sentences.

**Concepts mentioned:**
- modules
- libraries
- import random
- random.choice
- import
- from
- statistics
- Command-Line Arguments
- sys
- sys.argv (argument vector)
- IndexError
- sys.exit
- Slices
- Packages
- PyPI
- pip
- cowsay
- APIs (application programming interface)
- Requests
- json
- shuffle
- requests
- get()
- json.dumps()
- __name__ == "__main__"":
- raise_for_state()
- random.choice()
- random.choices()
- seed
- PEP8
- pylint


**Questions that came up:**
-  Professor mentioned its reasonable for a dictionary to store dictionaries, who's values are also dictionaries. Why?
- What are command line arguments?
- Packages vs Libraries
- What is an API? What is requests in relation?
- What does PEP8 specifically cover?
- What are get() use cases?

---

## 2. Blank Page Recall

Close the video and transcript. From memory only, answer: **What did I just learn?**

Aim for ~300-500 words. Gaps are the point — they show you what didn't stick.

[Write here without looking at anything]

From memory, and jotted down a few-worded concepts, I recall the lecture was primarily about modules, packages, and libraries, all of which come with separate sets of modules or usable functions that perform tasks that make the programmer's job easier. A module is a separate, abstracted file that contains functions that can be called from another module to perform a specific/repetitive task (at least I think). Libraries are collections of modules that give the programmer a wide variety of functions to import into their code. Import is the syntax for calling a module or library from an existing file; examples include import random or import sys. When used in conjunction with import, it means we only want to import a specific function from a specific module or library if we only need that module for specific functionality. Import random provides the programmer with tools to generate or manipulate randomness, such as randomly picking a value from a list or randomizing sets of numbers. Import statistics deals with statistics and their manipulation (a bit hazy on its actual uses since it was only briefly mentioned). Command-Line Arguments were mentioned, though I can't remember exactly; I assume it has to do with user inputs on the command line. Import sys; I can't remember all its functionality or what it's supposed to affect. Sys. argv, I believe, takes the user's input and puts it into a list. Sys.exit exits out of the program if called. Slices don't remember, and I can't remember the differences between packages and libraries. PyPI was mentioned, though I can't remember what their use case is. Pip is used when we want to install packages. cowsay was a fun import mentioned, which allowed ascii drawings of cows or even t-rexes to populate in the command line. API (application programming interface), I am a bit hazy on requests. get() retrieves data from a value, whether it's an API or otherwise. JSON was discussed, but I forgot everything said about it. The rest I don't remember other than random.choice(), random.choices(), and seed, which refer to the random picking mechanism out of a data set and a seed that offers predetermined randomness. Also, pylint, which I remember being discussed as a fast way to organize your code into a correct/readable format.


---

## 3. Gap-Fill

Now open the transcript. Compare to what you wrote above. What did you miss?

**Things I missed or got wrong (in my own words, not copy-pasted):**
- Statistics library: a bunch of modules dealing with statistics such as calculating mean, median, and mode.
- Command Line Argument: Allows you to provide an input not explicitly prompting the user for via input()
- Sys short for system contains functionality that's specific to the system itself, ie the command line.
- sys.argv or argument vector describes a list of all things a human typed into a prompt before they hit enter.
- Forgot to mention index error, just means list index is out of range
- Slices: I guess I knew this since I'm already doing slices on strings, I just forgot the specific namesake of what I was doing. Need to remember this.
- Libraries/packages are almost the same, packages just refer to 3rd-party libraries.
- PyPI is repository of software for python, hosts pip
- APIs refer to python files and functions, but more specifically 3rd-party services that you can write code/communicate with.
- requests is a library that allows you to make web requests/internet request via python code.
- json.dumps dumps a string and passes that function response.json as a return value, overall makes it a little easier to read/format.
- __name__=="__main__" - i still don't clearly understand this even after reading the transcript
- JSON - Javascript object notation: language agnostic format file for exchanging data between computers.

---

## 4. Feynman Pass

Pick the single most important concept from the lecture. Explain it as if to a curious non-programmer. No jargon unless you define it first.

**Concept:** [Libraries/Packages]

**Explanation:**
[Write 150-300 words in plain English. If you get stuck, you don't understand it yet — go back to the transcript, then try again here.]

What is a library or package? In Python, we often don't have access to certain functions to solve a problem while coding. We'd have to write specific code to solve the issue, but using a package library saves a lot of time. So what is a package or library? Let's put it this way: imagine you work at a car factory where every car needs its doors installed in the same exact way every time. You only have your screwdriver or handheld tools, whereby you would have to put in a lot of sweat to install the car door. Instead, you could import a factory robot that can install the car door perfectly every time, so long as you direct and configure it correctly. Additionally, the business you ordered the robot from has several other robots that help automate the hard parts of the other installation parts needed for each car. In this analogy, the robot business is essentially the library/package, and the individual robots would be the modules.


---

## 5. Problem Set Work

**Problems attempted:**
- [x] Problem 1: [Emojize]
- [x] Problem 2: [Frank, Ian and Glen’s Letters]
- [x] Problem 3: [Adieu, Adieu]
- [x] Problem 4: [Guessing Game]
- [x] Problem 5: [Little Professor]
- [x] Problem 5: [Bitcoin Price Index]

**Got stuck on:**
- Problem 2
- Problem 4
- Problem 5

**How I got unstuck (own work / asked Claude for concept / checked docs):**
- Asked claude for concept, debugged using print line by line, and checking docs
---

## 6. Reflection

Short and honest. This becomes your personalized study guide over time.

**What was hard this lecture?**
Definitely debugging something when I inevtiably get stuck, sometimes with new concepts its very hard to dig deeper to understand any logical errors

**What did I keep getting wrong?**
Same errors, same test cases failing time and time again, knowing when I've actually tried absolutely everything before consulting the tutor (Claude)

**What pattern am I noticing about how I learn this material?**
Application, perseverance, and a helping hand teaches me everything I need to know.

**One thing I want to remember for next time:**
If I get stuck and I find myself going in-circles despite identifying what's going on, reach out for help/

---

## 7. Self-Check (before moving on)

Answer without looking at notes:

- [X] Can I explain the main concept aloud in one sentence?
- [X] Can I write a simple code example of this concept from memory?
- [X] Do I know when I would use this vs. something similar?
- [X] Is there anything I'm still fuzzy on? → If yes, list it:
    - raise exceptions, try and except. I understand what they are, the syntax for its application, I just don't understand when its best to use them. I found a lot of problems can be solved entirely without them
    - Good code design/structure. As I learn more my code becomes more and more devolved/brute-forcish where I'm just trying to get code that works. I don't have the logic down yet for good design.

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
- Reach out sooner than later once you've ensured every avenue of debugging was attempted.
- Be more methodical in your code planning and code design.
