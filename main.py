#!/usr/bin/env python3
"""Simple command-line calculator."""

from calculator.operations import add, subtract, multiply, divide

OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def get_number(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ❌ Invalid number. Please try again.")


def main():
    print("=" * 36)
    print("       🧮  Python Calculator")
    print("=" * 36)

    while True:
        print("\nOperations: + | - | * | /")
        op = input("Choose operation (or 'q' to quit): ").strip()

        if op.lower() == "q":
            print("Goodbye! 👋")
            break

        if op not in OPERATIONS:
            print("  ❌ Unknown operation. Try +, -, *, or /.")
            continue

        a = get_number("Enter first number:  ")
        b = get_number("Enter second number: ")

        try:
            result = OPERATIONS[op](a, b)
            print(f"\n  ✅  {a} {op} {b} = {result}")
        except ZeroDivisionError as e:
            print(f"\n  ❌  Error: {e}")


if __name__ == "__main__":
    main()
