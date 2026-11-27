# Case Study 29: Password Policy Validation Engine
# Syllabus Scope: Variables, Conditionals, Loops, Strings, Lists, Tuples

print("=" * 68)
print("               PASSWORD POLICY VALIDATION ENGINE")
print("=" * 68)
print("1. Run Built-in Sample Passwords")
print("2. Enter Custom Password(s) to Validate")
choice = input("Select an option (1 or 2): ").strip()

passwords_to_check = []

if choice == "1":
    passwords_to_check = [
        "Campus@2026",
        "weak",
        "Admin1234!",
        "AAAbbb111@",
        "NoSpecialChar9",
        "Good Pass#99"
    ]
elif choice == "2":
    raw = input("Enter passwords separated by commas (or a single password): ")
    parts = raw.split(",")
    for p in parts:
        passwords_to_check.append(p)
else:
    print("Invalid option selected.")

special_chars = "!@#$%^&*()-_=+[]{};:,.<>?/"
prohibited_words = ["password", "admin", "1234", "qwerty", "welcome"]
min_length = 8

valid_count = 0
invalid_count = 0

for pwd in passwords_to_check:
    reasons = []

    # Rule 1: Minimum length
    if len(pwd) < min_length:
        reasons.append(f"Length is {len(pwd)}; minimum required is {min_length} characters.")

    # Rule 2: Character categories & whitespace check
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    has_space = False

    for ch in pwd:
        if "A" <= ch <= "Z":
            has_upper = True
        elif "a" <= ch <= "z":
            has_lower = True
        elif "0" <= ch <= "9":
            has_digit = True
        elif ch in special_chars:
            has_special = True
        elif ch == " " or ch == "\t":
            has_space = True

    if not has_upper:
        reasons.append("Missing uppercase letter (A-Z).")
    if not has_lower:
        reasons.append("Missing lowercase letter (a-z).")
    if not has_digit:
        reasons.append("Missing numeric digit (0-9).")
    if not has_special:
        reasons.append("Missing special character (e.g., !@#$%^&*).")
    if has_space:
        reasons.append("Contains whitespace, which is not allowed.")

    # Rule 3: Repetition check (3 or more consecutive identical characters)
    has_repeat = False
    if len(pwd) >= 3:
        i = 0
        while i <= len(pwd) - 3:
            if pwd[i] == pwd[i + 1] and pwd[i + 1] == pwd[i + 2]:
                has_repeat = True
                break
            i = i + 1
    if has_repeat:
        reasons.append("Contains 3 or more consecutive identical characters.")

    # Rule 4: Prohibited substring check (case-insensitive)
    pwd_lower = pwd.lower()
    matched_prohibited = []
    for bad in prohibited_words:
        if bad in pwd_lower:
            matched_prohibited.append(bad)
    if len(matched_prohibited) > 0:
        reasons.append("Contains prohibited substring(s): " + ", ".join(matched_prohibited))

    print("\n" + "-" * 68)
    print(f"Password Checked: '{pwd}'")
    if len(reasons) == 0:
        print("Result: VALID (Meets all security policy requirements)")
        valid_count = valid_count + 1
    else:
        print("Result: INVALID")
        print("Failed Conditions:")
        idx = 1
        for r in reasons:
            print(f"  {idx}. {r}")
            idx = idx + 1
        invalid_count = invalid_count + 1

if len(passwords_to_check) > 0:
    print("\n" + "=" * 68)
    print(f"Summary -> Total: {len(passwords_to_check)} | Valid: {valid_count} | Invalid: {invalid_count}")
