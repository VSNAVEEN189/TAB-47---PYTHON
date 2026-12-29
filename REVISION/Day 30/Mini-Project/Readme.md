# Employee Management System

## Project Overview

This is a Python-based Employee Management System developed as a mini-project to practise Object-Oriented Programming (OOP) concepts.

The project manages employee information, calculates salaries based on employee roles, displays employee details, and validates salary updates.

## Features

- Store employee name, employee ID, and salary.
- Support different employee roles, including Developer and Manager.
- Calculate salaries based on employee roles.
- Display employee details.
- Update salaries using getters and setters.
- Validate salary values to prevent invalid salary assignments.
- Handle invalid salary input using exception handling.

## OOP Concepts Used

1. Abstraction – Used an abstract Employee class to define a common structure.
2. Encapsulation – Used a private-style `__salary` attribute with getter and setter methods.
3. Inheritance – Developer and Manager inherit from the Employee class.
4. Constructor – Used `__init__()` to initialize employee details.
5. super() – Reused the parent class constructor in child classes.
6. Method Overriding – Implemented role-specific salary calculations.
7. Polymorphism – Used a common interface to work with different employee objects.
8. Exception Handling – Used ValueError to handle invalid initial salary values.

## Salary Calculation

- Developer: Base salary + ₹5,000.
- Manager: Base salary + ₹10,000.

## Technologies Used

- Python
- Object-Oriented Programming
- VS Code
- Git and GitHub

## Project Structure

Mini-Project/
│
├── Employee_Management.py
├── Problem_statement.txt
└── Readme.md


## Learning Outcome

Through this project, I practised combining multiple OOP concepts into one practical application. It helped me understand how abstraction, encapsulation, inheritance, and polymorphism work together in Python.