#                                                 tuple


# 1. Create a tuple containing five numbers
numbers = (10, 20, 30, 40, 50)
print("1.", numbers)

# 2. Tuple containing name, age, and city
person = ("Aman", 19, "Bihar")
print("2.", person[0], person[1], person[2])

# 3. Tuple of six fruits
fruits = ("Apple", "Mango", "Banana", "Orange", "Grapes", "Papaya")
print("3.", fruits[0], fruits[2], fruits[-1])

# 4. Slicing from index 2 to index 6
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
print("4.", numbers[2:7])

# 5. Reverse a tuple
print("5.", numbers[::-1])

# 6. Join two tuples
tuple1 = (10, 20, 30)
tuple2 = (40, 50, 60)
print("6.", tuple1 + tuple2)

# 7. Repeat a tuple three times
print("7.", tuple1 * 3)

# 8. Check whether 50 exists
if 50 in numbers:
    print("8. 50 exists")
else:
    print("8. 50 does not exist")

# 9. Count occurrences of 10
numbers2 = (10, 20, 10, 30, 10, 40)
print("9.", numbers2.count(10))

# 10. Find smallest, largest, and total
print("10. Smallest:", min(numbers2))
print("    Largest:", max(numbers2))
print("    Total:", sum(numbers2))

# 11. Print every element using for loop
print("11.")
for fruit in fruits:
    print(fruit)

# 12. Create a single-element tuple
single = (10,)
print("12.", single)
print(type(single))

# 13. Try to change an element in a tuple
# Uncomment the next two lines to observe the TypeError
# numbers[0] = 100
# print(numbers)

# 14. Tuple unpacking
student = ("Aman", 19, 85)
name, age, marks = student
print("14. Name:", name)
print("    Age:", age)
print("    Marks:", marks)

# 15. Swap two variables using tuple unpacking
a = 10
b = 20

a, b = b, a

print("15. a =", a)
print("    b =", b)
