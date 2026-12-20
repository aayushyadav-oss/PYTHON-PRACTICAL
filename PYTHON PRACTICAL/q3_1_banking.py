# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 3 | Question: 3.1
# Multi-Account Banking Application


class BankAccount:
    total_accounts = 0                         # class variables
    interest_rate = 4.0

    def __init__(self, acc_no, holder, balance=0.0):
        if not BankAccount.validate_account_number(acc_no):
            raise ValueError("Account number must be exactly 8 digits")
        self._acc_no = acc_no                  # protected
        self.holder = holder
        self.__balance = balance               # private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with {balance:.2f}")

    @property
    def acc_no(self):
        return self._acc_no

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount, min_balance=500):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if self.__balance - amount < min_balance:      # overdraft protection
            raise ValueError(f"Insufficient funds (minimum balance {min_balance} required)")
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred {amount:.2f} to {other.acc_no}")
        other.history.append(f"Received {amount:.2f} from {self.acc_no}")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self.history.append(f"Interest credited {interest:.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(acc_no):
        return isinstance(acc_no, str) and acc_no.isdigit() and len(acc_no) == 8

    def __str__(self):
        return f"[{self._acc_no}] {self.holder}: Rs.{self.__balance:.2f}"


accounts = {}


def get_acc(prompt="Account number: "):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        print("  Account not found.")
    return acc


def main():
    while True:
        print("\n===== BANK MENU =====")
        print("1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance")
        print("6.History 7.Add interest 8.Change rate 9.Bank info 0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                no = input("8-digit account number: ").strip()
                name = input("Holder name: ").strip()
                bal = float(input("Opening balance: "))
                accounts[no] = BankAccount(no, name, bal)
                print("  Created:", accounts[no])
            elif ch in {"2", "3"}:
                acc = get_acc()
                if acc:
                    amt = float(input("Amount: "))
                    acc.deposit(amt) if ch == "2" else acc.withdraw(amt)
                    print("  Done.", acc)
            elif ch == "4":
                src, dst = get_acc("From account: "), get_acc("To account: ")
                if src and dst:
                    src.transfer(dst, float(input("Amount: ")))
                    print("  Transfer successful.")
            elif ch == "5":
                acc = get_acc()
                if acc: print(" ", acc)
            elif ch == "6":
                acc = get_acc()
                if acc:
                    for h in acc.history: print("  -", h)
            elif ch == "7":
                acc = get_acc()
                if acc:
                    acc.add_interest(); print("  ", acc)
            elif ch == "8":
                BankAccount.set_interest_rate(float(input("New rate (%): ")))
                print("  Rate updated to", BankAccount.interest_rate)
            elif ch == "9":
                print(f"  Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            elif ch == "0":
                break
            else:
                print("  Invalid choice.")
        except ValueError as e:
            print("  Error:", e)


if __name__ == "__main__":
    main()
