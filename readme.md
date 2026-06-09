# Project 2: Expense Tracker | DecodeLabs 2026

A console-based financial utility application built in Python that allows users to continuously log expenditures, tracking a live running total in real-time.

### Key Skills Learned
* Accumulator Pattern: Using arithmetic assignment structures to dynamically aggregate numeric streams at runtime.
* Type Casting & Validation: Transforming string inputs safely into floating-point numbers (`float`).
* Defensive Constraints: Restricting mathematical logic errors by intercepting and rejecting negative integers/floats.
* Continuous Loop Architecture: Utilizing conditional break states within an active loop wrapper.

### Features
* Infinite interaction loop for ongoing data entry.
* Formatted real-time tracking displaying a running monetary total.
* Input screening that explicitly blocks negative cost entries.
* Graceful termination parameters accepting clean string triggers ('exit' or 'quit').

### How to Run
1. Ensure you have Python 3.x installed.
2. Run the script in your terminal:
   python project-02-expense-tracker.py

> Note: Data tracking operates within volatile memory, meaning state records reset completely upon program exit.