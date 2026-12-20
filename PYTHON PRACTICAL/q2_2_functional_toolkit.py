# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operations_count = 0                           # global variable


def track():
    global operations_count
    operations_count += 1


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"     # local variable
    return local_msg


def show_scope():
    track()
    local_var = "I am local"
    print("  Local  :", local_var)
    print("  Global operations so far:", operations_count)


# ---------- (c) Lambda / map / filter pipeline ----------
def pipeline(data):
    track()
    no_neg = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, no_neg))
    discounted = list(map(lambda x: round(x * 0.9, 2), no_neg))
    squared = list(map(lambda x: x ** 2, evens))
    print("  Cleaned (no negatives):", no_neg)
    print("  Even numbers          :", evens)
    print("  10% discounted values :", discounted)
    print("  Squares of evens      :", squared)


def main():
    global operations_count
    while True:
        print("\n===== FUNCTIONAL TOOLKIT =====")
        print("1. Recursive functions")
        print("2. Arguments & scope demo")
        print("3. Lambda/map/filter pipeline")
        print("4. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            track()
            n = int(input("Enter n (<= 20): "))
            print("  Fibonacci series:", [fibonacci(i) for i in range(n)])
            print(f"  {n}! =", factorial(n))
            nums = sorted(int(x) for x in input("Enter list (space-separated): ").split())
            print("  Sorted list:", nums, "| Sum:", list_sum(nums))
            t = int(input("Search for: "))
            idx = binary_search(nums, t)
            print("  Found at index" if idx != -1 else "  Not found", idx if idx != -1 else "")
        elif ch == "2":
            print(" ", greet("Asha"))
            print(" ", greet("Ravi", "Welcome"))
            print(" ", greet(punctuation="?", name="Meera", greeting="Hi"))   # keyword args
            show_scope()
        elif ch == "3":
            data = [float(x) for x in input("Enter numbers (space-separated): ").split()]
            pipeline(data)
        elif ch == "4":
            print("Total operations executed:", operations_count)
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
