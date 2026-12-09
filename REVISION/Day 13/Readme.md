# Python Functions Practice

## Overview
Today, I continued practising Python functions and focused on understanding how `return` works and how returned values can be reused in programs.

Completed 7 practice problems.

## Problems Practised

| No. | Problem | Concepts Used |
|---|---|---|
| 1 | Predicting output using `print()` and `return` | Print and Return |
| 2 | Reusing returned values in calculations | Return Values |
| 3 | Checking Positive, Negative, or Zero | Functions, Conditions |
| 4 | Finding the Largest Among Three Numbers | If-Elif-Else |
| 5 | Calculating the Sum of Even Numbers in a List | For Loop, Lists, Modulus |
| 6 | Counting Vowels in a String | For Loop, Strings, Conditions |
| 7 | Student Result Calculator | Functions, Parameters, Average, Conditions |

## Key Learnings

- `print()` displays output on the screen.
- `return` sends a value back to the function caller.
- Returned values can be stored in variables and reused.
- Functions can combine loops, conditions, and collections.
- Breaking a problem into smaller steps makes the logic easier to understand.

## Important Concept: print() vs return

```python
def calculate(a, b):
    print(a + b)

result = calculate(10, 20)
print(result)
```

Output:
```text
30
None
```

The function displays `30`, but it does not return a value. Therefore, the variable `result` stores `None`.

