# Case Study 02: Progressive Electricity Billing
# Syllabus Scope: Variables, Operators, Conditionals, Loops, Lists, Tuples, Unpacking

print("=" * 65)
print("        PROGRESSIVE ELECTRICITY BILLING & TREND ANALYZER")
print("=" * 65)
print("1. Run Built-in Sample Test Cases")
print("2. Enter Custom Monthly Readings")
choice = input("Select an option (1 or 2): ").strip()

datasets = []

if choice == "1":
    # Each dataset is (case_title, list_of_(month, units)_tuples)
    datasets.append((
        "Sample Case 1: Typical Household with Spike in May",
        [("Jan", 85), ("Feb", 120), ("Mar", 180), ("Apr", 210), ("May", 340), ("Jun", 290)]
    ))
    datasets.append((
        "Sample Case 2: Low Consumption (Rebate Eligible) & Invalid Entry",
        [("Jul", 60), ("Aug", 95), ("Sep", -15), ("Oct", 100)]
    ))
elif choice == "2":
    custom_readings = []
    count_str = input("Enter number of months to analyze (1-12): ").strip()
    if count_str.isdigit() and 1 <= int(count_str) <= 12:
        num_months = int(count_str)
        i = 0
        while i < num_months:
            month_name = input("  Enter month name (e.g., Jan): ").strip()
            if month_name == "":
                month_name = "Month-" + str(i + 1)
            units_str = input("  Enter units consumed (kWh): ").strip()
            if units_str.lstrip("-").isdigit():
                units_val = int(units_str)
            else:
                print("  Invalid unit input; recording as -1 for validation.")
                units_val = -1
            custom_readings.append((month_name, units_val))
            i = i + 1
        datasets.append(("Custom User Electricity Readings", custom_readings))
    else:
        print("Invalid number of months. Must be an integer between 1 and 12.")
else:
    print("Invalid option selected. Please run again and choose 1 or 2.")

fixed_charge = 75.0
unusual_increase_pct = 25.0

for dataset in datasets:
    case_title, readings = dataset
    print("\n" + "-" * 65)
    print(case_title)
    print("-" * 65)
    print("Month   | Units | Energy(Rs) | Fixed | Surcharge | Rebate | Total(Rs) | Status")
    print("-" * 65)

    valid_bills = []
    prev_bill = -1.0
    prev_month = ""
    unusual_months = []

    for record in readings:
        month, units = record
        if units < 0:
            print(f"{month:<7} | {units:>5} | INVALID READING (Units cannot be negative)")
            continue

        # Progressive slab calculation:
        # 0-100: 1.50 | 101-200: 2.50 | 201-300: 4.00 | >300: 6.00
        energy_charge = 0.0
        if units <= 100:
            energy_charge = units * 1.50
        elif units <= 200:
            energy_charge = (100 * 1.50) + ((units - 100) * 2.50)
        elif units <= 300:
            energy_charge = (100 * 1.50) + (100 * 2.50) + ((units - 200) * 4.00)
        else:
            energy_charge = (100 * 1.50) + (100 * 2.50) + (100 * 4.00) + ((units - 300) * 6.00)

        surcharge = 0.0
        if units > 300:
            surcharge = energy_charge * 0.10

        rebate = 0.0
        if units <= 100:
            rebate = energy_charge * 0.05

        total_bill = energy_charge + fixed_charge + surcharge - rebate
        status = "Normal"

        if prev_bill > 0:
            diff = total_bill - prev_bill
            pct_change = (diff / prev_bill) * 100.0
            if pct_change > unusual_increase_pct:
                status = f"SPIKE (+{pct_change:.1f}%)"
                unusual_months.append((prev_month, month, prev_bill, total_bill, pct_change))

        print(
            f"{month:<7} | {units:>5} | {energy_charge:>10.2f} | {fixed_charge:>5.2f} | "
            f"{surcharge:>9.2f} | {rebate:>6.2f} | {total_bill:>9.2f} | {status}"
        )

        valid_bills.append((month, units, total_bill))
        prev_bill = total_bill
        prev_month = month

    if len(valid_bills) > 0:
        total_amount = 0.0
        max_month, max_units, max_bill = valid_bills[0]
        min_month, min_units, min_bill = valid_bills[0]

        for b in valid_bills:
            m_name, m_units, m_total = b
            total_amount = total_amount + m_total
            if m_total > max_bill:
                max_bill = m_total
                max_month = m_name
            if m_total < min_bill:
                min_bill = m_total
                min_month = m_name

        avg_bill = total_amount / len(valid_bills)
        print("-" * 65)
        print(f"Summary -> Months Billed: {len(valid_bills)} | Average Bill: Rs {avg_bill:.2f}")
        print(f"Highest Bill: {max_month} (Rs {max_bill:.2f}) | Lowest Bill: {min_month} (Rs {min_bill:.2f})")

        if len(unusual_months) > 0:
            print("Unusual Increases Detected (> 25.0% jump):")
            for u in unusual_months:
                pm, cm, pb, cb, pct = u
                print(f"  - {pm} (Rs {pb:.2f}) -> {cm} (Rs {cb:.2f}) [+{pct:.1f}%]")
        else:
            print("Unusual Increases Detected: None")
