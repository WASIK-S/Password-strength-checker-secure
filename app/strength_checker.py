from app.entropy import calculate_entropy

COMMON_PATTERNS = [
    "1234", "password", "qwerty", "admin", "abcd"
]

def has_pattern(password: str) -> bool:
    lower_pwd = password.lower()
    return any(pattern in lower_pwd for pattern in COMMON_PATTERNS)

def estimate_crack_time(entropy: float) -> str:
    guesses_per_second = 10**10  # GPU assumption
    seconds = (2 ** entropy) / guesses_per_second

    if seconds < 60:
        return "Seconds"
    elif seconds < 3600:
        return "Minutes"
    elif seconds < 86400:
        return "Hours"
    elif seconds < 31536000:
        return "Days"
    else:
        return "Years"

def check_strength(password: str) -> dict:
    if len(password) > 128:
        return {"status": "Rejected", "reason": "Password too long"}

    entropy = calculate_entropy(password)
    pattern_found = has_pattern(password)
    crack_time = estimate_crack_time(entropy)

    if entropy < 40 or pattern_found:
        strength = "Weak"
    elif entropy < 60:
        strength = "Medium"
    elif entropy < 80:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "entropy": entropy,
        "strength": strength,
        "pattern_detected": pattern_found,
        "estimated_crack_time": crack_time
    }
