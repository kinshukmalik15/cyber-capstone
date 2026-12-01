
import re


def check_password(pw):
    score = 0
    tips = []

    if len(pw) >= 12:
        score += 1
    else:
        tips.append("Use at least 12 characters.")

    if re.search(r"[a-z]", pw) and re.search(r"[A-Z]", pw):
        score += 1
    else:
        tips.append("Mix uppercase and lowercase letters.")

    if re.search(r"\d", pw):
        score += 1
    else:
        tips.append("Add at least one digit.")

    if re.search(r"[^A-Za-z0-9]", pw):
        score += 1
    else:
        tips.append("Add at least one special character.")

    common = ["password", "123456", "qwerty", "admin", "india"]

    if any(c in pw.lower() for c in common):
        score -= 1
        tips.append("Avoid common words and patterns.")

    levels = {
        4: "Strong",
        3: "Good",
        2: "Weak"
    }

    result = levels.get(score, "Very weak") if score < 4 else "Strong"

    return result, tips


if __name__ == "__main__":
    pw = input("Enter a test password: ")

    strength, tips = check_password(pw)

    print("Strength:", strength)

    for t in tips:
        print("-", t)
