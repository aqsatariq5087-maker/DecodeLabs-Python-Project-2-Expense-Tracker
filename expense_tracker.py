"""
DecodeLabs Python Programming - Project 2
Project: Expense Tracker

This command-line program demonstrates:
- Continuous user input
- Numeric conversion
- Accumulator logic
- Error handling
- Sentinel value to stop the loop
- Final total display
"""

def get_expense():
    """Read one expense from the user or return None to stop."""
    while True:
        user_input = input("Enter expense amount or type 'quit' to finish: ").strip()

        if user_input.lower() == "quit":
            return None

        try:
            expense = float(user_input)

            if expense < 0:
                print("Expense cannot be negative. Please enter a valid amount.")
                continue

            return expense

        except ValueError:
            print("Invalid input. Please enter a number or type 'quit'.")


def main():
    total = 0.0
    expense_count = 0

    print("=" * 42)
    print("        DECODELABS EXPENSE TRACKER")
    print("=" * 42)
    print("Enter expenses one by one.")
    print("Type 'quit' when you are finished.\n")

    while True:
        expense = get_expense()

        if expense is None:
            break

        total += expense
        expense_count += 1

        print(f"Expense added: {expense:.2f}")
        print(f"Running total: {total:.2f}\n")

    print("\n" + "=" * 42)
    print("             EXPENSE SUMMARY")
    print("=" * 42)
    print(f"Number of expenses: {expense_count}")
    print(f"Total Spent: {total:.2f}")
    print("=" * 42)


if __name__ == "__main__":
    main()
