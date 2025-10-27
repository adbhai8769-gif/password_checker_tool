import re
import string
import math

def calculate_entropy(password):
    pool = 0
    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)
    if any(c.isspace() for c in password):
        pool += 1
    if pool == 0:
        return 0
    entropy = len(password) * math.log2(pool)
    return entropy

def password_analysis(password):
    analysis = {
        'length': len(password),
        'uppercase': sum(1 for c in password if c.isupper()),
        'lowercase': sum(1 for c in password if c.islower()),
        'digits': sum(1 for c in password if c.isdigit()),
        'special': sum(1 for c in password if c in string.punctuation),
        'whitespace': sum(1 for c in password if c.isspace()),
    }
    return analysis

def password_feedback(password):
    suggestions = []
    if len(password) < 8:
        suggestions.append("Password should be at least 8 characters long.")
    if not re.search(r"[A-Z]", password):
        suggestions.append("Include at least one uppercase letter.")
    if not re.search(r"[a-z]", password):
        suggestions.append("Include at least one lowercase letter.")
    if not re.search(r"[0-9]", password):
        suggestions.append("Include at least one digit (0-9).")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        suggestions.append("Include at least one special character (!@#$%^&* etc).")
    if ' ' in password:
        suggestions.append("Avoid whitespace in password.")

    return suggestions

def classify_strength(entropy):
    if entropy < 28:
        return "Very Weak"
    elif entropy < 36:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    elif entropy < 80:
        return "Strong"
    else:
        return "Very Strong"

if __name__ == "__main__":
    passwd = input("Enter password: ")

    analysis = password_analysis(passwd)
    entropy = calculate_entropy(passwd)
    feedback = password_feedback(passwd)
    strength = classify_strength(entropy)

    print("\nPassword Analysis:")
    print(f"- Length: {analysis['length']}")
    print(f"- Uppercase letters: {analysis['uppercase']}")
    print(f"- Lowercase letters: {analysis['lowercase']}")
    print(f"- Digits: {analysis['digits']}")
    print(f"- Special characters: {analysis['special']}")
    print(f"- Whitespace: {analysis['whitespace']}")
    print(f"- Entropy Score: {entropy:.2f} bits")
    print(f"- Strength: {strength}")

    if feedback:
        print("\nSuggestions to Improve:")
        for f in feedback:
            print(f"- {f}")
    else:
        print("\nYour password is strong!")

