password = input("Enter Password: ")

score = 0
suggestions = []

if len(password) >= 8:
    score += 1
else:
    suggestions.append("Use at least 8 characters")

if any(char.isupper() for char in password):
    score += 1
else:
    suggestions.append("Add uppercase letters")

if any(char.islower() for char in password):
    score += 1
else:
    suggestions.append("Add lowercase letters")

if any(char.isdigit() for char in password):
    score += 1
else:
    suggestions.append("Add numbers")

special_chars = "!@#$%^&*()_+-="

if any(char in special_chars for char in password):
    score += 1
else:
    suggestions.append("Add special characters")

if score <= 2:
    strength = "Weak"
elif score <= 4:
    strength = "Medium"
else:
    strength = "Strong"

print("\nPassword Strength:", strength)

if suggestions:
    print("\nSuggestions:")
    for item in suggestions:
        print("-", item)