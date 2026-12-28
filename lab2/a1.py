
# Starting lists
numbers = [10, 20, 30, 40, 50]
fruits  = ['алим', 'банана', 'лийр']

# Add 60 to end of numbers
numbers.append(60)

# Add 'жүрж' to beginning of fruits
fruits.insert(0, 'жүрж')

# Remove 30 from numbers
numbers.remove(30)

# Set 2nd element of fruits to 'үзэм' (index 1)
fruits[1] = 'үзэм'

# Merge both lists into a new one
combined = numbers + fruits

# Print length and sum of numbers
print("Length:", len(numbers))   # 5
print("Sum:", sum(numbers))       # 170
print("Numbers:", numbers)
print("Fruits:", fruits)
print("Combined:", combined)
