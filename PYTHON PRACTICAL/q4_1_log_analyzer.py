# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import random
import re
from collections import Counter
from datetime import datetime, timedelta

LEVELS = ["INFO", "WARNING", "ERROR"]
MESSAGES = {
    "INFO": ["User login successful", "Request processed", "Cache refreshed", "Backup completed"],
    "WARNING": ["Disk usage high", "Slow response detected", "Retry attempt triggered"],
    "ERROR": ["Database connection failed", "Timeout while processing request", "Service crashed"],
}

# 1. Generate sample log (write mode)
random.seed(42)
start = datetime(2026, 12, 1, 8, 0, 0)
with open("server.log", "w") as f:
    for i in range(25):
        level = random.choices(LEVELS, weights=[6, 3, 2])[0]
        ts = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {level} {random.choice(MESSAGES[level])}\n")

# 2. Parse (read mode)
lines = words = chars = 0
severity = Counter()
word_counter = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        words += len(line.split())
        chars += len(line)
        for lvl in LEVELS:
            if f" {lvl} " in line:
                severity[lvl] += 1
        # exclude timestamps & severity labels from word frequency
        text = line[20:].strip()
        for lvl in LEVELS:
            text = text.replace(lvl, "", 1)
        word_counter.update(re.findall(r"[a-zA-Z]+", text.lower()))

top5 = word_counter.most_common(5)

# 3. Write report (write mode)
with open("report.txt", "w") as r:
    r.write("===== SERVER LOG REPORT =====\n")
    r.write(f"Total lines      : {lines}\n")
    r.write(f"Total words      : {words}\n")
    r.write(f"Total characters : {chars}\n\n")
    r.write("Severity counts:\n")
    for lvl in LEVELS:
        r.write(f"  {lvl:<8}: {severity[lvl]}\n")
    r.write("\nTop 5 frequent words:\n")
    for w, c in top5:
        r.write(f"  {w:<12}: {c}\n")

# 4. Append audit log (append mode)
with open("audit.txt", "a") as a:
    a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print(open("report.txt").read())
print("Files created: server.log, report.txt, audit.txt")
