# Case Study 48: Tuple-Based Employee Shift Conflict Detection
# Syllabus Scope: Variables, Conditionals, Nested Loops, Lists, Tuples, Tuple Operations, Unpacking

print("=" * 72)
print("            TUPLE-BASED EMPLOYEE SHIFT CONFLICT DETECTION")
print("=" * 72)
print("1. Run Built-in Sample Shift Schedule")
print("2. Enter Custom Employee Shifts")
choice = input("Select an option (1 or 2): ").strip()

shifts = []

if choice == "1":
    # Tuple format: (emp_id, emp_name, day, start_hour_24, end_hour_24)
    shifts = [
        ("E101", "Kavya", "Mon", 9, 13),
        ("E101", "Kavya", "Mon", 12, 16),   # Overlaps 12-13
        ("E101", "Kavya", "Tue", 10, 14),
        ("E102", "Vikram", "Mon", 8, 12),
        ("E102", "Vikram", "Mon", 12, 17),  # Adjacent (not overlapping)
        ("E103", "Neha", "Wed", 14, 18),
        ("E103", "Neha", "Wed", 15, 17),    # Fully contained overlap
        ("E104", "Arjun", "Thu", 18, 15)    # Invalid shift (end <= start)
    ]
elif choice == "2":
    cnt_str = input("Enter number of shifts to check (1-20): ").strip()
    if cnt_str.isdigit() and 1 <= int(cnt_str) <= 20:
        cnt = int(cnt_str)
        for i in range(cnt):
            print(f"Shift {i + 1}:")
            eid = input("  Employee ID (e.g., E101): ").strip()
            ename = input("  Employee Name: ").strip()
            day = input("  Day (e.g., Mon): ").strip()
            st_str = input("  Start hour (0-23): ").strip()
            en_str = input("  End hour (1-24): ").strip()
            st = int(st_str) if st_str.isdigit() else -1
            en = int(en_str) if en_str.isdigit() else -1
            shifts.append((eid, ename, day, st, en))
    else:
        print("Invalid shift count.")
else:
    print("Invalid option selected.")

if len(shifts) > 0:
    valid_shifts = []
    invalid_shifts = []

    print("\nValidating Shift Tuples...")
    for s in shifts:
        emp_id, emp_name, day, start_hr, end_hr = s
        if emp_id == "" or day == "" or start_hr < 0 or end_hr > 24 or start_hr >= end_hr:
            invalid_shifts.append(s)
        else:
            valid_shifts.append(s)

    print(f"Total Shifts: {len(shifts)} | Valid: {len(valid_shifts)} | Invalid: {len(invalid_shifts)}")
    if len(invalid_shifts) > 0:
        print("Invalid Shift Records Flagged:")
        for inv in invalid_shifts:
            eid, ename, d, st, en = inv
            print(f"  ! ({eid}, {ename}, {d}, {st}:00-{en}:00) -> Invalid time interval or missing field.")

    # Detect overlapping assignments using nested loop and tuple unpacking
    conflicts = []
    conflicted_employees = []

    n = len(valid_shifts)
    for i in range(n):
        id1, name1, day1, s1, e1 = valid_shifts[i]
        for j in range(i + 1, n):
            id2, name2, day2, s2, e2 = valid_shifts[j]
            if id1 == id2 and day1.lower() == day2.lower():
                # Overlap condition: s1 < e2 and s2 < e1
                if s1 < e2 and s2 < e1:
                    overlap_start = s1 if s1 > s2 else s2
                    overlap_end = e1 if e1 < e2 else e2
                    conflict_tuple = (id1, name1, day1, (s1, e1), (s2, e2), (overlap_start, overlap_end))
                    conflicts.append(conflict_tuple)
                    if id1 not in conflicted_employees:
                        conflicted_employees.append(id1)

    print("\n" + "-" * 72)
    print("SHIFT CONFLICT REPORT")
    print("-" * 72)
    if len(conflicts) > 0:
        for c in conflicts:
            cid, cname, cday, iv1, iv2, ov = c
            iv1_s, iv1_e = iv1
            iv2_s, iv2_e = iv2
            ov_s, ov_e = ov
            print(
                f"CONFLICT -> {cid} ({cname}) on {cday}: "
                f"[{iv1_s:02d}:00-{iv1_e:02d}:00] vs [{iv2_s:02d}:00-{iv2_e:02d}:00] "
                f"(Overlap: {ov_s:02d}:00-{ov_e:02d}:00)"
            )
        print(f"\nEmployees with Conflicting Schedules ({len(conflicted_employees)}): {conflicted_employees}")
    else:
        print("No overlapping shift conflicts detected.")
