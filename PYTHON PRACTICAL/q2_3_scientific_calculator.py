# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def calculate(op, a, b=None):
    if op == "add":   return a + b
    if op == "sub":   return a - b
    if op == "mul":   return a * b
    if op == "div":   return a / b                 # may raise ZeroDivisionError
    if op == "pow":   return math.pow(a, b)        # may raise OverflowError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log":   return math.log(a)           # ValueError if a <= 0
    if op == "sin":   return math.sin(math.radians(a))
    if op == "cos":   return math.cos(math.radians(a))
    if op == "tan":   return math.tan(math.radians(a))
    raise ValueError("Unknown operation")


TWO_ARG = {"add", "sub", "mul", "div", "pow"}
ONE_ARG = {"sqrt", "log", "sin", "cos", "tan"}


def main():
    print("Operations:", ", ".join(sorted(TWO_ARG | ONE_ARG)), "| type 'history' or 'quit'")
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "quit":
            break
        if op == "history":
            for i, h in enumerate(history, 1):
                print(f"  {i}. {h}")
            continue
        try:
            a = float(input("First number: "))
            b = float(input("Second number: ")) if op in TWO_ARG else None
            result = calculate(op, a, b)
        except ZeroDivisionError:
            print("  Error: division by zero!")
        except OverflowError:
            print("  Error: result too large!")
        except NegativeSqrtError as e:
            print("  Error:", e)
        except ValueError as e:
            print("  Error: invalid input or math domain ->", e)
        else:
            print(f"  Result = {result:.6g}")
            history.append({"op": op, "a": a, "b": b, "result": result})
        finally:
            print(f"  [Audit] Calculations stored so far: {len(history)}")


if __name__ == "__main__":
    main()
