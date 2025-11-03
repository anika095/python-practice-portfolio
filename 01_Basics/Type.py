
# Integer:
age = 24
print("Age:", age)
print("Type of age:", type(age))

# Float:
height = 5.11
print("\nHeight:", height)
print("Type of height:", type(height))

# String:
name = "Anika"
print("\nName:", name)
print("Type of name:", type(name))

# Boolean:
is_student = True
print("\nIs student:", is_student)
print("Type of is_student:", type(is_student))

# List:
fruits = ["apple", "banana", "mango"]
print("\nFruits:", fruits)
print("Third fruit:", fruits[2])

# Tuple:
colors = ("red", "green", "blue")
print("\nColors:", colors)
print("Second color:", colors[1])

# Dictionary:
person = {
    "name": "Anika",
    "age": 24,
    "city": "Sylhet"
}
print("\nPerson Info:", person)
print("Name of Person:", person["name"])

# Set: (unique values only)
numbers = {1, 2, 2, 3, 4}
print("\nSet of numbers:", numbers)

# Type casting examples:
num_str = "10"
num_int = int(num_str)
print("\nString to Integer:", num_int, "| Type:", type(num_int))

# Printing with f-string: When you need to print variables inside text and want to show calculation directly
print(f"\nHello, I’m {name}, {age} years old, from {person['city']}.")

a = 5
b = 3
print(f"The sum of {a} and {b} is {a + b}.")

x = 10
y = 20
print(f"{x=}, {y=}, sum={x+y}")


pi = 3.1415926535
print(f"Value of pi: {pi:.2f}")   # 2 decimal places