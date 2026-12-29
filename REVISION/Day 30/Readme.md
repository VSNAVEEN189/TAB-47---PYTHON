# Python OOP Concepts

Today, I focused on two important Object-Oriented Programming concepts: Abstraction and Duck Typing.

I also completed an Employee Management System mini-project to apply the OOP concepts learned so far.

## 1. Abstraction

Abstraction is an OOP concept that hides implementation details and exposes only the essential functionality to the user.

In Python, abstraction can be implemented using the `ABC` module and the `@abstractmethod` decorator.

### Concepts Practised

- ABC (Abstract Base Class)
- @abstractmethod
- Abstract methods
- Implementing abstract methods in child classes

### Practical Example

Created a Notifications abstract class with an abstract `send()` method.

Implemented two child classes:

- EmailNotification – Sends email notifications.
- SMSNotification – Sends SMS notifications.

Each child class provides its own implementation of the `send()` method.

### Learning Outcome

Understood how an abstract class provides a common structure while allowing child classes to implement their own functionality.

## 2. Duck Typing

Duck Typing is a Python concept in which an object's behaviour matters more than its actual class or type.

The idea is:

"If an object behaves like a particular type, it can be used as that type."

### Concepts Practised

- Common method names
- Object behaviour
- Passing different objects to the same function
- Runtime polymorphism

### Practical Example

Created two classes:

- Printer – Implements a `work()` method to print a message.
- Scanner – Implements a `work()` method to print a scanning message.

Created a common function called `operate_device(device)` that calls `device.work()`.

Both objects were passed to the same function successfully.

### Learning Outcome

Understood how different objects can use the same function without requiring them to inherit from a common parent class.

## 3. Mini-Project

Employee Management System

Applied multiple OOP concepts in a single Python project.

The project includes:

- Abstraction
- Encapsulation
- Inheritance
- super()
- Method Overriding
- Polymorphism
- Exception Handling
- Salary Validation

See the `Mini-Project` folder for the implementation and project documentation.

## Technologies Used

- Python
- VS Code
- Git and GitHub