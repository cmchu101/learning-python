- if __name__ == "__main__": prevents code from running when the file is imported. Use it when your file defines functions others might want to import.

- Passing all test cases ≠ robust code. Always ask "what input would break this?"

- ... (ellipsis) in function bodies is a placeholder meaning "code goes here." Remove it once you've written the actual code.

- Stop wrapping things in str() dumbo

- range(n) generates 0 to n-1. range(a, b) generates a to b-1. range(a, b, step) adds a step. Memorize this.

- continue skips the rest of the current loop iteration. break exits the loop entirely. Different things.

- Use abs() for absolute value, not string manipulation to remove minus signs. Right tool for the job.

- enumerate() gives you both index and value in a loop. Use it instead of manual counters.

- For loop: i takes the value of each item, it's not a counter. for fruit in fruits means fruit IS each fruit, not a number.

- Short-circuit evaluation: Python evaluates and left to right and stops at the first False. Bounds checks go BEFORE the array access they protect. i+1 < len(s) and s[i+1] — never the reverse.

- Always verify you're running the right file before debugging logic.

-Plan before coding: 5 minutes of pseudocode/bullet points before touching Python. Describe what the program needs to do in English first.

- len(sys.argv) < 2 or len(sys.argv) > 2 simplifies to len(sys.argv) != 2. Look for unnecessary complexity.

- isinstance() after a type conversion is pointless — the conversion either succeeds or raises an error. Use try/except for input validation, not isinstance.

- Be consistent: every file gets a comment, main function, and if __name__ guard. No exceptions.

- Remove spec scaffolding (...) once real code is written. Dead code is noise.

- Loops that execute exactly once aren't loops. If you never reprompt, don't use while True.

- sys.exit() is for error bailouts, not normal program endings. Use return when the program is ending naturally.