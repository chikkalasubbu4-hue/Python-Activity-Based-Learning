# Case Study 26: Nested Loop Examination Seating Generator
# Syllabus Scope: Variables, Conditionals, Nested Loops, Pattern Generation, Lists, Nested Lists, Tuples, Unpacking

print("=" * 68)
print("          NESTED LOOP EXAMINATION SEATING GENERATOR")
print("=" * 68)
print("1. Run Built-in Sample Test Cases")
print("2. Enter Custom Classroom & Student Seating Parameters")
choice = input("Select an option (1 or 2): ").strip()

configurations = []

if choice == "1":
    # Config tuple: (label, rows, cols, reserved_list, alternate_seating, student_rolls)
    sample_rolls_1 = []
    n = 1
    while n <= 12:
        sample_rolls_1.append("CS" + str(100 + n))
        n = n + 1
    configurations.append((
        "Sample Case 1: 4x5 Hall, Alternate Seating ON, 2 Reserved Seats",
        4, 5, [(0, 0), (3, 4)], True, sample_rolls_1
    ))

    sample_rolls_2 = []
    n = 1
    while n <= 14:
        sample_rolls_2.append("EC" + str(200 + n))
        n = n + 1
    configurations.append((
        "Sample Case 2: 3x4 Hall, Alternate Seating OFF (Overflow Capacity Test)",
        3, 4, [(1, 1)], False, sample_rolls_2
    ))
elif choice == "2":
    r_str = input("Enter number of rows (1-10): ").strip()
    c_str = input("Enter number of columns (1-10): ").strip()
    alt_str = input("Enable alternate seating restriction? (y/n): ").strip().lower()
    res_str = input("Enter reserved seats as r,c separated by ';' (e.g., 1,1;2,3) or blank: ").strip()
    stu_str = input("Enter number of students to seat: ").strip()

    if r_str.isdigit() and c_str.isdigit() and stu_str.isdigit():
        rows = int(r_str)
        cols = int(c_str)
        stu_count = int(stu_str)
        if 1 <= rows <= 10 and 1 <= cols <= 10 and stu_count >= 0:
            alt_flag = (alt_str == "y" or alt_str == "yes")
            reserved = []
            if res_str != "":
                parts = res_str.split(";")
                for p in parts:
                    coords = p.strip().split(",")
                    if len(coords) == 2 and coords[0].strip().isdigit() and coords[1].strip().isdigit():
                        rr = int(coords[0].strip()) - 1
                        cc = int(coords[1].strip()) - 1
                        if 0 <= rr < rows and 0 <= cc < cols:
                            reserved.append((rr, cc))
            rolls = []
            k = 1
            while k <= stu_count:
                rolls.append("ST" + str(100 + k))
                k = k + 1
            configurations.append(("Custom Classroom Seating Plan", rows, cols, reserved, alt_flag, rolls))
        else:
            print("Dimensions must be 1..10 and student count >= 0.")
    else:
        print("Invalid numeric inputs.")
else:
    print("Invalid option selected.")

for cfg in configurations:
    label, rows, cols, reserved_seats, alternate_mode, students = cfg
    print("\n" + "-" * 68)
    print(label)
    print("-" * 68)

    total_capacity = rows * cols
    grid = []
    student_idx = 0
    reserved_count = 0
    blocked_alt_count = 0
    vacant_usable = 0

    for r in range(rows):
        row_list = []
        for c in range(cols):
            pos = (r, c)
            is_reserved = False
            for res_pos in reserved_seats:
                if res_pos == pos:
                    is_reserved = True
                    break

            if is_reserved:
                row_list.append("[ RES ]")
                reserved_count = reserved_count + 1
            elif alternate_mode and ((r + c) % 2 != 0):
                row_list.append("[ --- ]")
                blocked_alt_count = blocked_alt_count + 1
            else:
                if student_idx < len(students):
                    roll = students[student_idx]
                    row_list.append("[" + f"{roll:^5}" + "]")
                    student_idx = student_idx + 1
                else:
                    row_list.append("[EMPTY]")
                    vacant_usable = vacant_usable + 1
        grid.append(row_list)

    # Print column headers
    header = "      "
    for c in range(cols):
        col_id = "C" + str(c + 1)
        header = header + f"{col_id:^9}"
    print(header)

    # Print rows with row identifiers
    for r in range(rows):
        row_id = "R" + str(r + 1)
        line = f"{row_id:<4}: "
        for c in range(cols):
            line = line + grid[r][c] + "  "
        print(line)

    unseated = []
    while student_idx < len(students):
        unseated.append(students[student_idx])
        student_idx = student_idx + 1

    print("-" * 68)
    print(f"Total Physical Seats : {total_capacity}")
    print(f"Reserved Seats       : {reserved_count}")
    print(f"Alternate Blocked    : {blocked_alt_count}")
    print(f"Seated Students      : {len(students) - len(unseated)}")
    print(f"Vacant Usable Seats  : {vacant_usable}")
    if len(unseated) > 0:
        print(f"WARNING - Unseated ({len(unseated)}): {unseated}")
    else:
        print("Status               : All students successfully seated.")
