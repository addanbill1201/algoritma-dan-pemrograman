x = 6
y = 2

print("X =", x)
print("Y =", y)

# Bagian A: Urutan naik
print("\nBagian A: Urutan naik")
for i in range(1, 10 + x + 1):
    print(i, end=", ")

# Bagian B: Kelipatan 2
print("\n\nBagian B: Kelipatan 2")
for i in range(2, 2 * (5 + y) + 1, 2):
    print(i, end=", ")

# Bagian C: Urutan mundur
print("\n\nBagian C: Urutan mundur")
for i in range(10 + x, 0, -1):
    print(i, end=", ")
