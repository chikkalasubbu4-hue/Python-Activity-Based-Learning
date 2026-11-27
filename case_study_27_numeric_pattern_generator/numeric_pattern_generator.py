# Case Study 27: Advanced Numeric Pattern Generator
# Syllabus Scope: Variables, Operators, Conditionals, Loops, Nested Loops, Pattern Generation, Tuples

print("=" * 65)
print("             ADVANCED NUMERIC PATTERN GENERATOR")
print("=" * 65)
print("1. Run Built-in Sample Patterns (Valid & Invalid Dimension Checks)")
print("2. Generate Custom Pattern")
choice = input("Select an option (1 or 2): ").strip()

requests = []

if choice == "1":
    # Tuple format: (pattern_type, dimension_n)
    # pattern_type: "hollow" or "symmetric"
    requests.append(("hollow", 5))
    requests.append(("symmetric", 5))
    requests.append(("hollow", 1))   # Invalid: too small
    requests.append(("symmetric", 12))  # Invalid: exceeds single-digit alignment limit
elif choice == "2":
    print("Pattern Types: 1 = Hollow Numeric Diamond | 2 = Symmetric Numeric Diamond")
    p_choice = input("Choose pattern type (1 or 2): ").strip()
    n_str = input("Enter half-height dimension n (integer 2 to 9): ").strip()
    if n_str.lstrip("-").isdigit():
        n_val = int(n_str)
    else:
        n_val = -1
    if p_choice == "1":
        requests.append(("hollow", n_val))
    elif p_choice == "2":
        requests.append(("symmetric", n_val))
    else:
        print("Invalid pattern type selected.")
else:
    print("Invalid option selected.")

for req in requests:
    p_type, n = req
    print("\n" + "-" * 65)
    print(f"Pattern: {p_type.upper()} | Dimension n = {n}")
    print("-" * 65)

    # Validation for invalid dimensions
    if n < 2 or n > 9:
        print("VALIDATION ERROR: Dimension 'n' must be an integer between 2 and 9 for proper alignment.")
        continue

    if p_type == "hollow":
        # Upper half (1 to n)
        for i in range(1, n + 1):
            line = ""
            # Leading spaces
            for s in range(n - i):
                line = line + "  "
            # Numbers and inner spaces
            width = (2 * i) - 1
            for j in range(1, width + 1):
                if j == 1 or j == width:
                    line = line + str(i) + " "
                else:
                    line = line + "  "
            print(line)

        # Lower half (n-1 down to 1)
        for i in range(n - 1, 0, -1):
            line = ""
            for s in range(n - i):
                line = line + "  "
            width = (2 * i) - 1
            for j in range(1, width + 1):
                if j == 1 or j == width:
                    line = line + str(i) + " "
                else:
                    line = line + "  "
            print(line)

    elif p_type == "symmetric":
        # Upper half (1 to n)
        for i in range(1, n + 1):
            line = ""
            for s in range(n - i):
                line = line + "  "
            for num in range(1, i + 1):
                line = line + str(num) + " "
            for num in range(i - 1, 0, -1):
                line = line + str(num) + " "
            print(line)

        # Lower half (n-1 down to 1)
        for i in range(n - 1, 0, -1):
            line = ""
            for s in range(n - i):
                line = line + "  "
            for num in range(1, i + 1):
                line = line + str(num) + " "
            for num in range(i - 1, 0, -1):
                line = line + str(num) + " "
            print(line)
