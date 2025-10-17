import re

def check_password_strength(password):
    # Conditions for strong password
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    # Overall strength
    if not (length_error or digit_error or uppercase_error or lowercase_error or symbol_error):
        return "✅ Strong Password"
    elif len(password) >= 6 and sum([digit_error, uppercase_error, lowercase_error, symbol_error]) <= 2:
        return "🟡 Moderate Password"
    else:
        return "🔴 Weak Password"


# --- Main program ---
print("🔒 Password Strength Checker 🔒")
password = input("Enter your password: ")
strength = check_password_strength(password)
print(f"Password Strength: {strength}")
