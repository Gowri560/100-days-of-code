import random
import string

def generate_password(length=12, use_digits=True, use_symbols=True):
    letters = string.ascii_letters
    digits = string.digits if use_digits else ""
    symbols = "!@#$%^&*()-_=+[]{};:,.<>?/|`~" if use_symbols else ""
    all_chars = letters + digits + symbols

    if not all_chars:
        return "Error: No character sets selected."

    password = []
    if use_digits:
        password.append(random.choice(digits))
    if use_symbols:
        password.append(random.choice(symbols))
    password.append(random.choice(letters))
    password += random.choices(all_chars, k=length - len(password))
    random.shuffle(password)
    return "".join(password)

print("Generated Password:", generate_password(12))
