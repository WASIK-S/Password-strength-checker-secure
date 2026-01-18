import math

def calculate_entropy(password: str) -> float:
    charset_size = 0

    if any(c.islower() for c in password):
        charset_size += 26
    if any(c.isupper() for c in password):
        charset_size += 26
    if any(c.isdigit() for c in password):
        charset_size += 10
    if any(not c.isalnum() for c in password):
        charset_size += 32  # common symbols

    if charset_size == 0:
        return 0

    entropy = math.log2(charset_size ** len(password))
    return round(entropy, 2)
