# Number Guessing Game

A lightweight Python script created for a university assignment to practice logic and input handling.

## How it works
1. The program generates a random integer between **1 and 9**.
2. The user is granted **3 attempts**.
3. The script validates that the input is a digit to avoid `ValueErrors`.
4. If the user guesses correctly, they win; otherwise, the correct number is revealed after 3 failures.

## Concepts used
* `import random`
* `while` loops with `else` blocks
* String cleaning with `.strip()`
* Input validation with `.isdigit()`
