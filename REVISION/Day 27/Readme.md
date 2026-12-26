# Python OOP Revision

## Overview
Continued revising Object-Oriented Programming (OOP) concepts in Python, focusing on Encapsulation and controlled access to class attributes.

## Topics Covered
- Encapsulation
- Public and Private-style Attributes
- Constructors (`__init__()`)
- Instance Methods
- Getters and Setters (concept introduction)

## Practical Implementation – Bank Account System

Created a Bank Account class using Python OOP concepts.

### Features
- Initialize account holder and balance.
- Store account balance using a private-style attribute (`__balance`).
- Display account holder and current balance.
- Deposit money with positive amount validation.
- Withdraw money with amount and available balance validation.

## Testing
Tested different transaction scenarios:

- Successful deposit of ₹2,000.
- Rejected zero and negative deposits.
- Successful withdrawal of ₹5,000.
- Rejected zero and negative withdrawals.
- Rejected withdrawals exceeding the available balance.

Final balance after testing: ₹47,000.

## Key Learnings
- Encapsulation helps organize data and related methods within a class.
- Private-style attributes use double underscores and Python name mangling.
- Methods can provide controlled access to private-style attributes.
- Conditional statements help validate transactions.
- Getters retrieve attribute values, while setters update them with validation