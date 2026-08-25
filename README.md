# DecodeLabs Python Programming — Project 2

## Expense Tracker

This repository contains my **DecodeLabs Python Programming Project 2**\.

The project is a command\-line **Expense Tracker** that allows users to continuously enter expense amounts and then displays the **Total Spent**\.

## Project Objective

The goal of this project is to practice:

- Continuous user input
- Mathematical operations
- Accumulator logic
- Numeric conversion
- Error handling
- `while` loops
- Sentinel values
- Final output display

## Core Logic

The project follows the accumulator pattern:

```python
total += new_expense
```

Each new expense is added to the current total\.

## How the Program Works

1. The program starts with:

```python
total = 0.0
```

2. The user enters an expense amount\.
3. The input is converted to a number\.
4. The expense is added to the running total\.
5. The program continues asking for more expenses\.
6. The user types `quit` to stop\.
7. The program displays the final total spent\.

## Input → Process → Output

### Input

The user enters expense amounts\.

### Process

The program converts the input into a numeric value and adds it to the accumulator\.

### Output

The program displays the running total and final total spent\.

## Defensive Coding

The program uses `try` and `except ValueError` so invalid text input does not crash the program\.

It also rejects negative expense values\.

## Example

```text
==========================================
        DECODELABS EXPENSE TRACKER
==========================================
Enter expenses one by one.
Type 'quit' when you are finished.

Enter expense amount or type 'quit' to finish: 100
Expense added: 100.00
Running total: 100.00

Enter expense amount or type 'quit' to finish: 50
Expense added: 50.00
Running total: 150.00

Enter expense amount or type 'quit' to finish: 20
Expense added: 20.00
Running total: 170.00

Enter expense amount or type 'quit' to finish: quit

==========================================
             EXPENSE SUMMARY
==========================================
Number of expenses: 3
Total Spent: 170.00
==========================================
```

## Files

```text
DecodeLabs_Python_Project_2_Expense_Tracker/
├── expense_tracker.py
├── README.md
└── .gitignore
```

## How to Run

Make sure Python 3 is installed\.

Open a terminal in the project folder and run:

```bash
python expense_tracker.py
```

## Internship Details

**Program:** DecodeLabs Industrial Training
**Batch:** 2026
**Domain:** Python Programming
**Project:** Project 2 — Expense Tracker
