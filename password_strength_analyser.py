import re
import secrets
import string

# Take password input
password = input("Enter Password: ")

score = 0

print("\nChecking Password Strength...\n")

# Length Check
if len(password) >= 8:
    score += 1
else:
    print("❌ Password should contain at least 8 characters")

# Uppercase Check
if re.search(r"[A-Z]", password):
    score += 1
else:
    print("❌ Add uppercase letters")

# Lowercase Check
if re.search(r"[a-z]", password):
    score += 1
else:
    print("❌ Add lowercase letters")

# Number Check
if re.search(r"[0-9]", password):
    score += 1
else:
    print("❌ Add numbers")

# Special Character Check
if re.search(r"[!@#$%^&*]", password):
    score += 1
else:
    print("❌ Add special characters")

# Display strength
print("\nPassword Strength Result:")

if score <= 2:
    print("🔴 Weak Password")
elif score <= 4:
    print("🟡 Medium Password")
else:
    print("🟢 Strong Password")

# Generate strong password suggestion
characters = string.ascii_letters + string.digits + "!@#$%^&*"

suggested_password = ''.join(secrets.choice(characters) for i in range(12))

print("\nSuggested Strong Password:")
print(suggested_password)
