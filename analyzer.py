
import re
from common_passwords import is_common_password

def analyze_password(password):

    score = 0
    suggestions = []
    checks = {}

    # 1. Password length
    if len(password) >= 12:
        score += 2
        checks["length"] = True
    else:
        checks["length"] = False
        suggestions.append(
            "Use at least 12 characters."
        )

    # 2. Uppercase letters
    checks["uppercase"] = bool(
        re.search(r"[A-Z]", password)
    )

    if checks["uppercase"]:
        score += 1
    else:
        suggestions.append(
            "Include uppercase letters."
        )

    # 3. Lowercase letters
    checks["lowercase"] = bool(
        re.search(r"[a-z]", password)
    )

    if checks["lowercase"]:
        score += 1
    else:
        suggestions.append(
            "Include lowercase letters."
        )

    # 4. Numbers
    checks["numbers"] = bool(
        re.search(r"[0-9]", password)
    )

    if checks["numbers"]:
        score += 1
    else:
        suggestions.append(
            "Include numbers."
        )

    # 5. Special characters
    checks["special"] = bool(
        re.search(r"[^A-Za-z0-9]", password)
    )

    if checks["special"]:
        score += 1
    else:
        suggestions.append(
            "Include special characters."
        )

    # 6. Common password detection
    checks["common"] = not is_common_password(password)

    if not checks["common"]:
        score = 0
        suggestions.append(
            "This is a commonly used password. Choose a less predictable one."
        )

    # 7. Repeated character detection
    repeated = bool(
        re.search(r"(.)\1{2,}", password)
    )

    if repeated:
        score = max(0, score - 2)
        suggestions.append(
            "Avoid repeating the same character three or more times."
        )

    # 8. Predictable sequence detection
    predictable_patterns = [
        "1234", "2345", "3456",
        "abcd", "bcde", "cdef",
        "qwerty", "asdf"
    ]

    sequence_found = any(
        pattern in password.lower()
        for pattern in predictable_patterns
    )

    if sequence_found:
        score = max(0, score - 2)
        suggestions.append(
            "Avoid predictable character sequences."
        )

    # 9. Whitespace warning
    if password != password.strip():
        suggestions.append(
            "Remove accidental spaces at the beginning or end."
        )

    # 10. Final score limit
    score = min(6, max(0, score))

    # 11. Strength classification
    if score >= 5 and len(password) >= 12:
        strength = "Strong"

    elif score >= 3:
        strength = "Medium"

    else:
        strength = "Weak"

    # Avoid calling a common or predictable password strong
    if not checks["common"] or sequence_found or repeated:
        if score >= 5:
            strength = "Medium"

    if len(password) < 8:
        strength = "Weak"

    return strength, score, suggestions, checks