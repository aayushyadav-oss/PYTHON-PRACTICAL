# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics (nested tuples)

def grade_for(pct):
    if pct >= 90: return "A"
    if pct >= 75: return "B"
    if pct >= 60: return "C"
    if pct >= 40: return "D"
    return "F"


def read_students():
    n = int(input("Number of students: "))
    students = ()
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = int(input("  Roll no : "))
        name = input("  Name    : ").strip()
        marks = tuple(int(input(f"  Marks in subject {k + 1} (0-100): ")) for k in range(4))
        students += ((roll, name, marks),)       # tuple packing
    return students


def main():
    students = read_students()
    results = []
    for roll, name, (m1, m2, m3, m4) in students:   # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        results.append((roll, name, total, pct, grade_for(pct), min(m1, m2, m3, m4) >= 40))
    results = tuple(results)

    print("\n" + "=" * 62)
    print(f"{'Roll':<6}{'Name':<16}{'Total':>7}{'Percent':>10}{'Grade':>8}{'Pass':>8}")
    print("=" * 62)
    for roll, name, total, pct, grade, passed in results:
        print(f"{roll:<6}{name:<16}{total:>7}{pct:>9.2f}%{grade:>8}{'Yes' if passed else 'No':>8}")

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"\nClass topper  : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer : {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for s in range(4):
        avg = sum(st[2][s] for st in students) / len(students)
        print(f"  Subject {s + 1}: {avg:.2f}")

    print(f"\nStudents passing all subjects: {sum(r[5] for r in results)}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked list (by percentage):")
    for rank, name in enumerate(ranked, 1):
        print(f"  {rank}. {name}")
    print("Ranked tuple:", ranked)


if __name__ == "__main__":
    main()
