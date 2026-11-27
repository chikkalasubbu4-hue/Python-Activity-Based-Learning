# Case Study 12: Attendance Recovery Computation
# Syllabus Scope: Variables, Operators, Conditionals, Loops, Lists, Tuples, Unpacking

print("=" * 65)
print("             ATTENDANCE RECOVERY COMPUTATION SYSTEM")
print("=" * 65)
print("1. Run Built-in Sample Test Cases")
print("2. Enter Custom Student Attendance Data")
choice = input("Select an option (1 or 2): ").strip()

test_cases = []

if choice == "1":
    # Tuple format: (student_name, attended, total, threshold_pct)
    test_cases.append(("Ananya (Near Threshold)", 52, 80, 75.0))
    test_cases.append(("Rohan (Already Eligible)", 68, 80, 75.0))
    test_cases.append(("Meera (Severe Shortage)", 20, 60, 75.0))
    test_cases.append(("Invalid Record Check", 85, 80, 75.0))
elif choice == "2":
    name = input("Enter student name: ").strip()
    if name == "":
        name = "Student"
    att_str = input("Enter classes attended: ").strip()
    tot_str = input("Enter total classes conducted: ").strip()
    thr_str = input("Enter required attendance % (e.g., 75): ").strip()

    if att_str.isdigit() and tot_str.isdigit() and thr_str.replace(".", "", 1).isdigit():
        test_cases.append((name, int(att_str), int(tot_str), float(thr_str)))
    else:
        print("Invalid numeric input. Please enter valid positive numbers.")
else:
    print("Invalid option selected.")

# Future attendance scenarios: (scenario_label, attended_per_block, block_size)
scenarios = [
    ("100% Consecutive Attendance (1/1)", 1, 1),
    ("90% Future Attendance (9/10)", 9, 10),
    ("80% Future Attendance (4/5)", 4, 5),
]

for case in test_cases:
    student_name, attended, total, threshold = case
    print("\n" + "-" * 65)
    print(f"Student: {student_name}")
    print("-" * 65)

    if total <= 0 or attended < 0 or attended > total or threshold <= 0 or threshold > 100:
        print("INVALID DATA: Ensure total > 0, 0 <= attended <= total, and 0 < threshold <= 100.")
        continue

    current_pct = (attended / total) * 100.0
    print(f"Current Record   : {attended}/{total} classes ({current_pct:.2f}%)")
    print(f"Target Threshold : {threshold:.2f}%")

    if current_pct >= threshold:
        print("Eligibility      : ALREADY ELIGIBLE (0 recovery classes needed).")
        # Also show buffer: how many consecutive classes can be missed while staying >= threshold
        missable = 0
        sim_total = total
        while (attended / (sim_total + 1)) * 100.0 >= threshold:
            missable = missable + 1
            sim_total = sim_total + 1
        print(f"Absence Buffer   : Can miss up to {missable} upcoming class(es) safely.")
    else:
        print("Eligibility      : SHORTAGE - Recovery Plan Across Scenarios:")
        for sc in scenarios:
            sc_label, gain_per_block, block_size = sc
            scenario_rate = (gain_per_block / block_size) * 100.0
            if scenario_rate <= threshold and threshold == 100.0:
                print(f"  * {sc_label}: Impossible to reach 100% after an absence.")
                continue
            if scenario_rate <= threshold:
                print(
                    f"  * {sc_label}: Cannot recover (scenario rate {scenario_rate:.1f}% "
                    f"<= target {threshold:.1f}%)."
                )
                continue

            sim_att = attended
            sim_tot = total
            added_classes = 0
            step_index = 0
            max_limit = 5000

            while ((sim_att / sim_tot) * 100.0) < threshold and added_classes < max_limit:
                pos_in_block = step_index % block_size
                if pos_in_block < gain_per_block:
                    sim_att = sim_att + 1
                sim_tot = sim_tot + 1
                added_classes = added_classes + 1
                step_index = step_index + 1

            final_pct = (sim_att / sim_tot) * 100.0
            if final_pct >= threshold:
                print(
                    f"  * {sc_label}: Need {added_classes} future class(es) "
                    f"-> {sim_att}/{sim_tot} ({final_pct:.2f}%)"
                )
            else:
                print(f"  * {sc_label}: Exceeded {max_limit} classes without reaching target.")
