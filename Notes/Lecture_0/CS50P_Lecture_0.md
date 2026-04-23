# CS50P — Week [0]: [Lecture 0]

**Date watched:** [2026-18-04]
**Time spent (lecture + notes):** [3]

---

## 1. While Watching (minimal notes only)

Just jot concept names and questions. Do NOT transcribe. Do NOT pause to write full sentences.

**Concepts mentioned:**
- Text-Editor = Program for Writing Text (code)
- Terminal Window / CLI / Command-Line Interface; interacts with underlying computer
- Python = files end in .py
- Python = language+interpreter = handles process in translating our files to computer language (0s and 1s)
- Functions - action/verb that allows you to do something (bite sized actions computers are set to perform)
- argument = input to a function that influences its behaviour
- Side effect - something that appears on the screen, ie. hello world printed from function
- mistakes = bug
- input() - prompts user for input
- return value - "returns" something to the user/human/input
- variables - container that stores a value/number/text/image/video/etc
- one equal sign is the assignment operator (=), copies from right to left whatever the return value of the function on the right is
- string / str - sequence of text, word, sentence, paragraph, etc
- read the docs if you don't understand something
- print docs: end='\n', makes a new line. sep=' ' or separator makes a new space if multiple args are given to print
- parameters - used to explain what data is sent to a function
- fstring - tells python to format thigns in a specific way
- method - built into function 
- integer / int = integers, no decimal, just numbers
- interactive mode = executes code interactively
- dual variables (first, last = input(some string).split" ")
- float = number with a decimal point. floating point value, a real number
- round = takes input/# and rounds it to the nearest integer. 
- print(f"{z:,}") this will automatically include commas to separate integers
- print(f"{z:.2f}") - adds 2 decimal points to integers
- round(number, 2) - adds 2 decimal points to integer
- def - calls your own function (defines/declares your function)
- def hello(to="world"): - defines a function hello, paramater is to, world is the value assigned to "to" in case no there is no input by programmer
- def main() - main part of the program
- ** squares something with another, pow(n, x) raises n to the power of x


**Questions that came up:**
- N/A
-

---

## 2. Blank Page Recall

Close the video and transcript. From memory only, answer: **What did I just learn?**

Aim for ~300-500 words. Gaps are the point — they show you what didn't stick.

[Write here without looking at anything]

I learned how Python can be used to solve problems in various ways and the intricate methods we can use to achieve several solutions. The lecture was, in essence, an introduction to Python. Base terminology covered included data types (strings, integers, floats), print, functions (printf, round, pow), returns, parameters, split, strip, lstrip, rstrip, comments, and use cases for functions and documentation. A string is a type of data that identifies letters, words, sentences, or even paragraphs. An integer is a data type that defines whole numbers. A float defines decimals. Print returns or "prints" display data to the console. Printf formats information that will display to the console. Round rounds float values to the nearest whole number. Pow raises the initial input parameter to the power of the second parameter. Return just means the value that is "returned" to the user when an argument is executed. Parameters are the initial input or lack thereof, which you can supply to a method or function, which provides a command of what they need to do or define how they should operate. Split splits the return in the lecture's example strings by a specific character, which you can store in separate variables. x,y = z.split(" "). Strip strips all white spaces before or after a string. lstrip strips all leading white space from the string. rstrip strips all whitespace to the right of a string. Comments are made using the "#" symbol, which allows you to add comments to explain sections of code. Functions are defined by def, which allows you to make executable blocks of code that perform a specific task. Lastly, documentation, although briefly discussed, is important because any issues or problems arising from Python's built-in methods can be quickly diagnosed. It should be treated as a go-to for how to utilize Python to its fullest.

---

## 3. Gap-Fill

Now open the transcript. Compare to what you wrote above. What did you miss?

**Things I missed or got wrong (in my own words, not copy-pasted):**
- IDE / Integrate Development Environment / VSCode
- Terminal / CLI / Command Line Interface
- Github
---

## 4. Feynman Pass

Pick the single most important concept from the lecture. Explain it as if to a curious non-programmer. No jargon unless you define it first.

**Concept:** [String Manipulation]

**Explanation:**
[Write 150-300 words in plain English. If you get stuck, you don't understand it yet — go back to the transcript, then try again here.]
String manipulation was the most discussed topic during the lecture. Specifically, the different ways we can manipulate strings and convert other data to strings. More importantly, we covered several built-in methods, string formatting, and how to use variables, functions, and print to display, store, and manipulate strings in meaningful ways. Specific to strings, methods like strip, rstrip, lstrip, split, and concatenation via the "+". What ties into strings is manipulating how print outputs what's visible after we manipulate, specifically how it's formatted when displayed to the user. Print has 3 parameters: the input itself (or output of the string manipulation), end="\n", which gives us an option on how the print method ends its output (by default it displays a new line), and sep=" ", which separates values of the input by a character or string given to sep. Printf allows for more defined formatting of the output, as denoted by print(f"{}") syntax.

---

## 5. Problem Set Work

**Problems attempted:**
- [X] Problem 1: [Indoor Voice]
- [X] Problem 2: [Playback Speed]
- [X] Problem 3: [Making Faces]
- [X] Problem 4: [Einstein]
- [X] Problem 5: [Tip Calculator]

**Got stuck on:**
- N/A

**How I got unstuck (own work / asked Claude for concept / checked docs):**
- Did not truly get stuck, other than having to consult python docs I was able to work through everything. All cases passed via CS50.

---

## 6. Reflection

Short and honest. This becomes your personalized study guide over time.

**What was hard this lecture?**
N/A

**What did I keep getting wrong?**
N/A

**What pattern am I noticing about how I learn this material?**
I noticed I do better by doing rather than reading/writing. I learned more performing the practice sets than I did via lecture, although I think watching the lecture and taking notes does help get my feet wet in the content.

**One thing I want to remember for next time:**
Consult Python Docs if stuck. Don't str() or unnecessary typing when not needed. One-liner solutions/brevity doesn't always mean clear/readable.



---

## 7. Self-Check (before moving on)

Answer without looking at notes:

- [X] Can I explain the main concept aloud in one sentence?
- [X] Can I write a simple code example of this concept from memory?
- [X] Do I know when I would use this vs. something similar?
- [X] Is there anything I'm still fuzzy on? → If yes, list it:
    - I still am not able to pull every single built-in python method or function yet without consulting Python's docs.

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
- Get comfortable with Python's in-built docs
- Feel a bit weak on using print(f"{}") formatting syntax, need to practice this
