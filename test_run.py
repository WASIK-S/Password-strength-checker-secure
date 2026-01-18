from app.strength_checker import check_strength

passwords = [
    "123456",
    "Password@123",
    "X9$kL!pQ2@W#",
    "qwerty"
]

for p in passwords:
    print(p, check_strength(p))
