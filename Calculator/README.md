# Calculator

**Day 10 — 100 Days of Code: The Complete Python Pro Bootcamp**

A command-line calculator that performs addition, subtraction, multiplication and division, supports decimal numbers, and lets the user continue with the previous result or start a new calculation.

## How it works

1. Display the ASCII logo and request the first number.
2. Display the operators stored as keys in the `operations` dictionary.
3. Request the selected operator and the second number.
4. Retrieve the selected function from the dictionary and call it with both numbers.
5. Display the calculation and its result.
6. If the user selects `Y`, reuse the result as the first number.
7. If the user selects `N`, finish the current session; the outer loop starts a new one.

## Python concepts used

| Concept | How it is used |
| --- | --- |
| Functions and parameters | `add()`, `subtract()`, `multiply()` and `divide()` receive two numbers. |
| Return values | Each mathematical function returns its result. |
| Dictionary | Maps operator strings to mathematical functions. |
| Function references | Stores functions as values without calling them, then retrieves and calls the selected one. |
| Variables and reassignment | Stores user input and assigns the previous result to `first_number`. |
| Floating-point numbers | Supports whole numbers and decimal inputs. |
| Boolean flag | `should_continue` controls the current calculation session. |
| `for` loop | Displays the dictionary's operator keys. |
| `while` loops | Continue calculations and restart the calculator without recursion. |
| `if` / `else` | Decides whether to accumulate the result or reset. |
| F-strings | Format calculations and the continuation prompt. |
| Module import | `import art` loads the ASCII logo from the local module. |
| Main guard | Runs the interactive program only when the script is executed directly. |

## Functions and methods

| Function or method | Purpose |
| --- | --- |
| `add(n1, n2)` | Adds two numbers. |
| `subtract(n1, n2)` | Subtracts the second number from the first. |
| `multiply(n1, n2)` | Multiplies two numbers. |
| `divide(n1, n2)` | Divides the first number by the second. |
| `calculator()` | Manages a calculation session. |
| `input()` | Receives user input as text. |
| `float()` | Converts numeric input to a floating-point number. |
| `print()` | Displays the interface and calculation results. |
| `.strip()` | Removes surrounding whitespace. |
| `.lower()` | Accepts uppercase or lowercase continuation choices. |

## Example

```text
Enter the first number: 10
Select an operator: +
Enter the second number: 5
10.0 + 5.0 = 15.0
Continue calculating with 15.0? (Y/N): y
Select an operator: *
Enter the second number: 2
15.0 * 2.0 = 30.0
Continue calculating with 30.0? (Y/N): n
```

Selecting `N` starts a fresh session with a new first number.

## Run the project

Requires Python 3. No external libraries or packages are required.

From the repository root:

```bash
python Calculator/main.py
```

On Windows, use `py Calculator/main.py` if preferred.

## What I learned

- How to store and retrieve function references in a dictionary.
- How to call a selected function dynamically using user input.
- How to reuse return values in consecutive calculations.
- How to handle repeating calculation sessions with two loops rather than recursive calls.
- How to organise code across local Python modules.

## Current limitations

This beginner project assumes valid numeric inputs and operators. Invalid numbers or operators and division by zero are not handled. Any continuation response other than `Y` starts a fresh session. Floating-point arithmetic may display rounding artefacts. Use the terminal interrupt (Ctrl+C) or the IDE stop button to exit. Printing blank lines does not erase terminal history.
