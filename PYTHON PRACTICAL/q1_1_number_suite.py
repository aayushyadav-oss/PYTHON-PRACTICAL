# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def read_int(prompt):
    """Read an integer with explicit type casting and validation."""
    while True:
        try:
            return int(input(prompt))          # explicit type casting
        except ValueError:
            print("  Invalid input! Please enter a whole number.")


def option_prime():
    n = read_int("Enter a number (>= 2): ")
    if n < 2:
        print("  Number must be >= 2.")
        return
    factors = prime_factors(n)
    print(f"  Prime factors of {n}: {factors}")
    print(f"  Is {n} prime? {'Yes' if factors == [n] else 'No'}")


def option_arm_pal():
    n = read_int("Enter a non-negative number: ")
    if n < 0:
        print("  Please enter a non-negative number.")
        return
    s = str(n)
    power = len(s)
    arm_sum = sum(int(d) ** power for d in s)
    print(f"  Armstrong number? {'Yes' if arm_sum == n else 'No'}")
    print(f"  Palindrome?       {'Yes' if s == s[::-1] else 'No'}")


def option_gcd_lcm():
    a = read_int("Enter first number : ")
    b = read_int("Enter second number: ")
    x, y = abs(a), abs(b)
    while y:                                   # Euclid's algorithm using % operator
        x, y = y, x % y
    gcd = x
    lcm = abs(a * b) // gcd if gcd else 0
    print(f"  GCD = {gcd}, LCM = {lcm}")


def option_pyramid():
    rows = read_int("Enter number of rows: ")
    for i in range(1, rows + 1):               # nested loops
        for _ in range(rows - i):
            print(" ", end=" ")
        for j in range(1, i + 1):
            print(j, end=" ")
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. Future option (coming soon)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("  Invalid choice! Try again.")
            continue                           # re-prompt on invalid choice

        if choice == "0":
            print("Goodbye!")
            break                              # exit program
        elif choice == "1":
            option_prime()
        elif choice == "2":
            option_arm_pal()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        elif choice == "5":
            pass                               # placeholder for future option


if __name__ == "__main__":
    main()
