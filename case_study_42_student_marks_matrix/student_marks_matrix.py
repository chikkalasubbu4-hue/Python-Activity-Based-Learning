# Case Study 42: Student Marks Matrix Analysis
# Syllabus Scope: Variables, Conditionals, Nested Loops, Lists, Nested Lists, Tuples, Unpacking

print("=" * 72)
print("                   STUDENT MARKS MATRIX ANALYSIS")
print("=" * 72)
print("1. Run Built-in Sample Marks Matrix")
print("2. Enter Custom Student Marks Matrix")
choice = input("Select an option (1 or 2): ").strip()

datasets = []

if choice == "1":
    students = ["Aarav", "Bhavna", "Chirag", "Divya", "Eshan"]
    subjects = ["Math", "Physics", "Python", "English"]
    marks_matrix = [
        [88, 76, 94, 82],
        [92, 85, 90, 89],
        [45, 52, 68, 55],
        [91, 88, 92, 85],
        [64, 49, 73, 58]
    ]
    datasets.append(("Sample Class Matrix (5 Students x 4 Subjects)", students, subjects, marks_matrix))
elif choice == "2":
    s_str = input("Enter number of students (1-20): ").strip()
    sub_str = input("Enter number of subjects (1-10): ").strip()
    if s_str.isdigit() and sub_str.isdigit() and 1 <= int(s_str) <= 20 and 1 <= int(sub_str) <= 10:
        num_s = int(s_str)
        num_sub = int(sub_str)
        students = []
        subjects = []
        for j in range(num_sub):
            sub_name = input(f"  Enter Subject {j + 1} name: ").strip()
            if sub_name == "":
                sub_name = "Sub" + str(j + 1)
            subjects.append(sub_name)

        marks_matrix = []
        valid_matrix = True
        for i in range(num_s):
            stu_name = input(f"  Enter Student {i + 1} name: ").strip()
            if stu_name == "":
                stu_name = "Student" + str(i + 1)
            students.append(stu_name)
            row = []
            for j in range(num_sub):
                m_str = input(f"    Mark for {stu_name} in {subjects[j]} (0-100): ").strip()
                if m_str.isdigit() and 0 <= int(m_str) <= 100:
                    row.append(int(m_str))
                else:
                    print("    Invalid mark! Defaulting to 0.")
                    row.append(0)
            marks_matrix.append(row)
        datasets.append(("Custom Student Marks Matrix", students, subjects, marks_matrix))
    else:
        print("Invalid student or subject count.")
else:
    print("Invalid option selected.")

low_subject_threshold = 65.0
pass_mark = 40

for data in datasets:
    title, students, subjects, matrix = data
    num_students = len(students)
    num_subjects = len(subjects)

    print("\n" + "-" * 72)
    print(title)
    print("-" * 72)

    # Row-wise statistics (per student)
    student_totals = []
    student_avgs = []
    print(f"{'Student':<12} | {'Marks':<22} | {'Total':>5} | {'Avg':>6} | {'High':>4} | {'Low':>3}")
    print("-" * 72)

    highest_total = -1
    for i in range(num_students):
        row = matrix[i]
        row_total = 0
        row_high = row[0]
        row_low = row[0]
        marks_str = ""

        for j in range(num_subjects):
            val = row[j]
            row_total = row_total + val
            if val > row_high:
                row_high = val
            if val < row_low:
                row_low = val
            marks_str = marks_str + f"{val:>3} "

        row_avg = row_total / num_subjects
        student_totals.append(row_total)
        student_avgs.append(row_avg)
        if row_total > highest_total:
            highest_total = row_total

        print(f"{students[i]:<12} | {marks_str:<22} | {row_total:>5} | {row_avg:>6.2f} | {row_high:>4} | {row_low:>3}")

    # Top performer(s)
    top_performers = []
    for i in range(num_students):
        if student_totals[i] == highest_total:
            top_performers.append((students[i], student_totals[i], student_avgs[i]))

    print("\nTop Performer(s):")
    for tp in top_performers:
        tp_name, tp_tot, tp_avg = tp
        print(f"  * {tp_name} -> Total: {tp_tot} | Average: {tp_avg:.2f}%")

    # Column-wise statistics (per subject)
    print("\nSubject-Wise Statistics:")
    print(f"{'Subject':<12} | {'Class Avg':>9} | {'Highest':>7} | {'Lowest':>6} | {'Pass Count':>10} | {'Flag'}")
    print("-" * 72)

    weak_subjects = []
    for j in range(num_subjects):
        col_total = 0
        col_high = matrix[0][j]
        col_low = matrix[0][j]
        pass_cnt = 0

        for i in range(num_students):
            val = matrix[i][j]
            col_total = col_total + val
            if val > col_high:
                col_high = val
            if val < col_low:
                col_low = val
            if val >= pass_mark:
                pass_cnt = pass_cnt + 1

        col_avg = col_total / num_students
        flag = "OK"
        if col_avg < low_subject_threshold:
            flag = "LOW AVG"
            weak_subjects.append((subjects[j], col_avg))

        print(
            f"{subjects[j]:<12} | {col_avg:>9.2f} | {col_high:>7} | {col_low:>6} | "
            f"{pass_cnt:>4}/{num_students:<5} | {flag}"
        )

    if len(weak_subjects) > 0:
        print(f"\nSubjects with Low Average (< {low_subject_threshold:.1f}):")
        for ws in weak_subjects:
            sub_n, sub_a = ws
            print(f"  - {sub_n}: {sub_a:.2f}")
    else:
        print(f"\nAll subjects meet the class average target (>= {low_subject_threshold:.1f}).")
