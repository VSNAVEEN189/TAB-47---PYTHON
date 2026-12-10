# Python Functions: Default and Keyword Arguments

## Overview

my Python Learning Journey, I practised Python function arguments and learned how to make functions more flexible using default arguments and keyword arguments.

Completed 9 practice problems.

## Problems Practised

| No. | Problem | Concepts Used |
|---|---|---|
| 1 | Welcome Function | Default Arguments |
| 2 | Calculate Bill | Default Parameters, Return |
| 3 | Calculate Discount | Percentage Calculation, Default Arguments |
| 4 | Calculate Salary | Default Arguments, Arithmetic |
| 5 | Student Details | Keyword Arguments |
| 6 | Calculate Total | Keyword Arguments, Tax Calculation |
| 7 | Order Details | Default + Keyword Arguments |
| 8 | Student Marks Calculator | Default Arguments, Keyword Arguments, Average |
| 9 | Calculate Final Price | Default Arguments, Keyword Arguments, Discount Calculation |

## Key Concepts Learned

### 1. Default Arguments

A default argument is a parameter that already has a value assigned in the function definition.

Example:

```python
def welcome(name="Guest"):
    print("Welcome", name)

welcome("Naveen")
welcome()
```

Output:

```text
Welcome Naveen
Welcome Guest
```

When an argument is not provided, Python uses the default value.

### 2. Keyword Arguments

Keyword arguments allow us to pass values by specifying parameter names.

Example:

```python
def student_details(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

student_details(course="BCA", name="Naveen", age=22)
```

Using keyword arguments, we can pass values in a different order from the function definition.

### 3. Combining Default and Keyword Arguments

We can combine both concepts to create flexible functions.

Example:

```python
def calculate_final_price(product, price, quantity=1, discount=0):
    total = price * quantity
    final_price = total - (total * discount / 100)
    return final_price

print(calculate_final_price(
    quantity=3,
    discount=20,
    price=50000,
    product="Mobile"
))
```

Output:

```text
120000.0
```

## Key Learnings

- How to define default parameter values.
- How to override default values when calling a function.
- How to use keyword arguments.
- How to pass arguments in a different order using parameter names.
- How to combine default and keyword arguments.
- How to build practical calculations using functions and return statements.
