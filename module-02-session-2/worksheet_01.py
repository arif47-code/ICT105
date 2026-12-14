# ICT105 Worksheet 1 - Session 2: Syntax, Variables, Types, and Operators

# 1. Variable Declaration and Types
a = 15
b = 12
print("Expected types: <class 'int'> and <class 'int'>")
print("Type of a:", type(a))
print("Type of b:", type(b))
print("-" * 40)


# 2. Basic Arithmetic Operations
print("Expected addition (15 + 12):27 | Actual:", a + b)
print("Expected subtraction (15 - 12):3 | Actual:", a - b)
print("Expected multiplication (15 * 12):180 | Actual:", a * b)
print("Expected division (15 / 12):1.25 | Actual:", a / b)
print("-" * 40)


# 3. Using Variables and Typing Casting
c = int(a / b)  # Cast float division result (1.25) to integer (1)
print("Expected c (int): 1 <class 'int'> | Actual:", c, type(c))

c = float(c)    # Convert c to a float (1.0)
print("Expected c (float): 1.0 <class 'float'> | Actual:", c, type(c))
print("-" * 40)


# 4. Working with Strings
message = "The result of a divided by b is? "
full_message = message + str(c)  # Convert float c to str before concatenating
print("Expected: The result of a divided by b is? 1.0")
print("Actual:  ", full_message)
print("-" * 40)


# 5. Using Comparison Operators
print("Expected (a > b): True  | Actual:", a > b)
print("Expected (a == b): False | Actual:", a == b)