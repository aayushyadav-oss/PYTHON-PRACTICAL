# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

# 1. Create the CSV
rows = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 88, "Pass"], [2, "Diya", "ECE", 92, "Pass"],
    [3, "Kabir", "CSE", 35, "Fail"], [4, "Meera", "ME", 76, "Pass"],
    [5, "Rohan", "ECE", 58, "Pass"], [6, "Sana", "CSE", 95, "Pass"],
    [7, "Tara", "ME", 41, "Pass"],   [8, "Vivek", "ECE", 29, "Fail"],
    [9, "Isha", "ME", 83, "Pass"],   [10, "Neel", "CSE", 67, "Pass"],
    [11, "Zoya", "ECE", 71, "Pass"],
]
with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

# 2. Read the CSV
with open("students.csv", newline="") as f:
    records = [{**r, "ID": int(r["ID"]), "Score": float(r["Score"])} for r in csv.DictReader(f)]

# 3. Summary statistics
scores = [r["Score"] for r in records]
print(f"Records: {len(records)} | Mean: {sum(scores)/len(scores):.2f} | Min: {min(scores)} | Max: {max(scores)}")
groups = defaultdict(list)
for r in records:
    groups[r["Branch"]].append(r["Score"])
print("Per-branch:")
for b, s in groups.items():
    print(f"  {b}: count={len(s)}, mean={sum(s)/len(s):.2f}")

# 4. Filter (threshold)
THRESHOLD = 60
filtered = [r for r in records if r["Score"] >= THRESHOLD]
print(f"Records with Score >= {THRESHOLD}: {len(filtered)}")

# 5. Export JSON
with open("students.json", "w") as f:
    json.dump(filtered, f, indent=4)

# 6. Export XML
root = ET.Element("students")
for r in filtered:
    st = ET.SubElement(root, "student", id=str(r["ID"]))
    for k in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(st, k.lower()).text = str(r[k])
ET.indent(root)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

# 7. Export styled HTML table
html = ["<html><head><title>Student Report</title><style>",
        "body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:60%}",
        "th{background:#2c3e50;color:#fff}th,td{border:1px solid #ccc;padding:8px;text-align:center}",
        "tr:nth-child(even){background:#f2f2f2}</style></head><body>",
        f"<h2>Students with Score &ge; {THRESHOLD}</h2><table>",
        "<tr>" + "".join(f"<th>{h}</th>" for h in rows[0]) + "</tr>"]
for r in filtered:
    html.append("<tr>" + "".join(f"<td>{r[h]}</td>" for h in rows[0]) + "</tr>")
html.append("</table></body></html>")
with open("students.html", "w") as f:
    f.write("\n".join(html))

print("Created: students.csv, students.json, students.xml, students.html")
