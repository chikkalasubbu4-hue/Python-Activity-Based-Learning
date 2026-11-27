# Case Study 35: Text Compression Using Character Runs
# Syllabus Scope: Variables, Operators, Conditionals, Loops, Strings, Lists, Tuples

print("=" * 68)
print("            TEXT COMPRESSION USING CHARACTER RUNS (RLE)")
print("=" * 68)
print("1. Run Built-in Sample Strings")
print("2. Enter Custom String to Compress")
choice = input("Select an option (1 or 2): ").strip()

sample_inputs = []

if choice == "1":
    sample_inputs = [
        "AAABBBCCDAA",
        "WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWB",
        "ABCDE",
        "AABCC",
        ""
    ]
elif choice == "2":
    user_text = input("Enter a text string (non-numeric characters): ")
    sample_inputs.append(user_text)
else:
    print("Invalid option selected.")

for text in sample_inputs:
    print("\n" + "-" * 68)
    print(f"Original String : '{text}'")

    if len(text) == 0:
        print("Status          : EMPTY STRING (Nothing to compress).")
        continue

    has_digit = False
    for ch in text:
        if "0" <= ch <= "9":
            has_digit = True
            break

    if has_digit:
        print("Warning         : Input contains digits; RLE counts may be ambiguous on decode.")

    # Run-Length Encoding using loops and character comparison
    encoded = ""
    current_char = text[0]
    run_count = 1
    i = 1

    while i < len(text):
        if text[i] == current_char:
            run_count = run_count + 1
        else:
            encoded = encoded + current_char + str(run_count)
            current_char = text[i]
            run_count = 1
        i = i + 1

    # Append final run
    encoded = encoded + current_char + str(run_count)

    orig_len = len(text)
    enc_len = len(encoded)
    diff = orig_len - enc_len
    ratio = (diff / orig_len) * 100.0

    print(f"Encoded String  : '{encoded}'")
    print(f"Original Length : {orig_len} | Encoded Length: {enc_len}")

    if enc_len < orig_len:
        print(f"Compression     : BENEFICIAL (Saved {diff} chars, {ratio:.1f}% reduction)")
    elif enc_len == orig_len:
        print("Compression     : NEUTRAL (No size reduction; keep original)")
    else:
        print(f"Compression     : NOT BENEFICIAL (Expanded by {-diff} chars; keep original)")
