print("Squares:")
for i in range(1, 11):
    print(i, "→", i ** 2)

# Cubes of odd numbers only
print("\nCubes of odd numbers:")
for i in range(1, 11):
    if i % 2 != 0:
        print(i, "→", i ** 3)

# Sum of 1 to 10
total = sum(range(1, 11))
print("\nSum 1–10:", total)