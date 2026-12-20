# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor
import string


def mask_token(word):
    """Mask emails (a***@domain) and phone numbers (******1234)."""
    if "@" in word and not word.startswith("@"):
        user, domain = word.split("@", 1)
        return user[0] + "*" * (len(user) - 1) + "@" + domain
    core = word.rstrip(string.punctuation)
    tail = word[len(core):]
    digits = "".join(c for c in core if c.isdigit())
    if len(digits) >= 10:
        return "*" * (len(core) - 4) + core[-4:] + tail
    return word


def text_report(text):
    words = [w.strip(string.punctuation) for w in text.split()]
    words = [w for w in words if w]
    sentences = sum(text.count(ch) for ch in ".!?") or 1

    upper = sum(c.isupper() for c in text)
    lower = sum(c.islower() for c in text)
    digits = sum(c.isdigit() for c in text)
    spaces = sum(c.isspace() for c in text)
    special = len(text) - upper - lower - digits - spaces

    palindromes = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    reversed_words = " ".join(w[::-1] for w in words)
    masked = " ".join(mask_token(w) for w in text.split())

    print("\n------ TEXT REPORT ------")
    print(f"Word count        : {len(words)}")
    print(f"Sentence count    : {sentences}")
    print(f"Uppercase letters : {upper}")
    print(f"Lowercase letters : {lower}")
    print(f"Digits            : {digits}")
    print(f"Special symbols   : {special}")
    print(f"Spaces            : {spaces}")
    print(f"Palindrome words  : {palindromes if palindromes else 'None'}")
    print(f"Reversed words    : {reversed_words}")
    print(f"Masked preview    : {masked}")


def password_audit(pwd):
    rules = {
        "Length >= 10":            len(pwd) >= 10,
        "Mixed case":              any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
        "Contains a digit":        any(c.isdigit() for c in pwd),
        "Contains a symbol":       any(c in string.punctuation for c in pwd),
        "No spaces":               " " not in pwd,
    }
    score = sum(rules.values())
    print("\n------ PASSWORD AUDIT ------")
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
    label = ["Very Weak", "Very Weak", "Weak", "Moderate", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


if __name__ == "__main__":
    para = input("Enter a paragraph: ")
    pwd = input("Enter a candidate password: ")
    text_report(para)
    password_audit(pwd)
