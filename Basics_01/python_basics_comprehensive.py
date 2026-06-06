"""
================================================================================
PYTHON BASICS - COMPREHENSIVE GUIDE
================================================================================
This module demonstrates Python fundamentals with best practices and naming conventions.

Topics Covered:
- Comments (single and multiple)
- Print statements (different ways)
- User input
- Data types (all)
- Constants and variables
- Declaration and initialization
- Characters and strings
- Type conversion/casting
- Operators (arithmetic, comparison, logical, assignment)
- Conditional statements (if, elif, else)
- Control statements (loops: for, while, break, continue)
- Naming conventions and best practices

Author: Python Learner
Date: 2024
================================================================================
"""

# ============================================================================
# 1. COMMENTS - BEST PRACTICES
# ============================================================================

# Single-line comment: Used for brief explanations
# Use clear, concise language and proper grammar

"""
Multi-line comments:
- Use triple quotes for docstrings and extended comments
- Explain the 'why', not just the 'what'
- Keep them updated with code changes
"""


# ============================================================================
# 2. NAMING CONVENTIONS - BEST PRACTICES
# ============================================================================

"""
Python Naming Conventions (PEP 8):
- Variables & functions: snake_case (lowercase with underscores)
- Classes: PascalCase (capitalize each word)
- Constants: UPPER_CASE_WITH_UNDERSCORES
- Private variables: prefix with underscore (_variable)
- Avoid single letter variables (except in loops) and unclear names
"""

# GOOD: Clear, descriptive names
user_name = "Alice"
student_age = 25
MAX_ATTEMPTS = 5

# AVOID: Unclear names
# x = 10
# a = 20


# ============================================================================
# 3. CONSTANTS AND VARIABLES - DECLARATION AND INITIALIZATION
# ============================================================================

"""
Constants: Values that should not change after initialization
Variables: Values that can be modified during execution
"""

# Constants (conventionally in UPPER_CASE)
PI = 3.14159
GRAVITY = 9.8
MAX_USERS = 100
DATABASE_HOST = "localhost"

# Variables (in snake_case) - Declaration and Initialization
first_name = "John"
last_name = "Doe"
current_year = 2024
is_active = True

print("\n" + "="*70)
print("CONSTANTS AND VARIABLES")
print("="*70)
print(f"PI constant: {PI}")
print(f"Student name: {first_name} {last_name}")
print(f"Current year: {current_year}")
print(f"Active status: {is_active}")


# ============================================================================
# 4. DATA TYPES - ALL TYPES WITH EXAMPLES
# ============================================================================

print("\n" + "="*70)
print("DATA TYPES")
print("="*70)

# Numeric Data Types
# a) Integer (int) - whole numbers
integer_value = 42
negative_integer = -15
zero_value = 0

print(f"\nInteger type:")
print(f"  Value: {integer_value}, Type: {type(integer_value)}")
print(f"  Negative: {negative_integer}, Type: {type(negative_integer)}")

# b) Float - decimal numbers
float_value = 3.14
scientific_notation = 2.5e-3
negative_float = -0.75

print(f"\nFloat type:")
print(f"  Value: {float_value}, Type: {type(float_value)}")
print(f"  Scientific: {scientific_notation}, Type: {type(scientific_notation)}")

# c) Complex - complex numbers (real + imaginary)
complex_number = 3 + 4j
another_complex = complex(2, 5)

print(f"\nComplex type:")
print(f"  Value: {complex_number}, Type: {type(complex_number)}")
print(f"  Another: {another_complex}, Type: {type(another_complex)}")

# String Data Type
# Character (single character string)
character = 'A'
single_quote_string = 'Hello'
double_quote_string = "World"
triple_quote_string = """This is a
multi-line
string"""

print(f"\nString type:")
print(f"  Character: {character}, Type: {type(character)}")
print(f"  Single quotes: {single_quote_string}, Type: {type(single_quote_string)}")
print(f"  Double quotes: {double_quote_string}, Type: {type(double_quote_string)}")

# Boolean Data Type - True or False
is_python_fun = True
is_learning = False
is_student = True

print(f"\nBoolean type:")
print(f"  is_python_fun: {is_python_fun}, Type: {type(is_python_fun)}")
print(f"  is_learning: {is_learning}, Type: {type(is_learning)}")

# Sequence Data Types

# a) List - ordered, mutable, allows duplicates
fruits_list = ["apple", "banana", "orange", "apple"]
numbers_list = [1, 2, 3, 4, 5]
mixed_list = [1, "hello", 3.14, True, None]

print(f"\nList type:")
print(f"  Fruits: {fruits_list}, Type: {type(fruits_list)}")
print(f"  Numbers: {numbers_list}")
print(f"  Mixed: {mixed_list}")

# b) Tuple - ordered, immutable, allows duplicates
coordinates = (10, 20)
rgb_color = (255, 128, 0)
single_item_tuple = (42,)  # Note the comma for single item

print(f"\nTuple type:")
print(f"  Coordinates: {coordinates}, Type: {type(coordinates)}")
print(f"  Color: {rgb_color}")

# c) Range - immutable sequence of numbers
range_sequence = range(1, 6)
range_with_step = range(0, 10, 2)

print(f"\nRange type:")
print(f"  Range 1-5: {list(range_sequence)}, Type: {type(range_sequence)}")
print(f"  Range with step: {list(range_with_step)}")

# Mapping Data Type
# Dictionary - key-value pairs, mutable, unordered (Python 3.7+)
student_info = {
    "name": "John",
    "age": 20,
    "gpa": 3.8,
    "enrolled": True
}

print(f"\nDictionary type:")
print(f"  Student info: {student_info}, Type: {type(student_info)}")

# Set Data Type - unordered, mutable, no duplicates
unique_numbers = {1, 2, 3, 4, 5}
unique_fruits = {"apple", "banana", "orange"}
unique_with_duplicates = {1, 2, 2, 3, 3, 3}

print(f"\nSet type:")
print(f"  Numbers: {unique_numbers}, Type: {type(unique_numbers)}")
print(f"  Duplicates removed: {unique_with_duplicates}")

# Frozen Set - immutable set
frozen_set_example = frozenset([1, 2, 3, 4, 5])

print(f"\nFrozen Set type:")
print(f"  Value: {frozen_set_example}, Type: {type(frozen_set_example)}")

# Special Data Type
# None - represents absence of value
empty_value = None
result = None

print(f"\nNone type:")
print(f"  Value: {empty_value}, Type: {type(empty_value)}")


# ============================================================================
# 5. PRINT STATEMENTS - DIFFERENT WAYS
# ============================================================================

print("\n" + "="*70)
print("PRINT STATEMENTS - DIFFERENT WAYS")
print("="*70)

# a) Basic print
print("\nBasic print:")
print("Hello, World!")

# b) Multiple arguments
print("\nMultiple arguments:")
print("Name:", "Alice", "Age:", 25)

# c) Print with separator
print("\nWith separator (sep parameter):")
print("apple", "banana", "orange", sep="-")
print("one", "two", "three", sep=" | ")

# d) Print with end parameter
print("\nWith end parameter (instead of newline):")
print("No newline", end="")
print(" - continues on same line")

# e) f-strings (formatted strings) - RECOMMENDED
print("\nf-strings (modern and recommended):")
name = "Bob"
age = 30
salary = 50000.75
print(f"Name: {name}, Age: {age}, Salary: ${salary:.2f}")

# f) String formatting with format() method
print("\nUsing format() method:")
print("Name: {}, Age: {}, City: {}".format("Charlie", 28, "NYC"))
print("Name: {name}, Age: {age}".format(name="Diana", age=35))

# g) String concatenation
print("\nString concatenation:")
greeting = "Hello"
subject = "World"
print(greeting + ", " + subject + "!")

# h) Print with multiple lines
print("\nMultiple lines:")
print("""
This is line 1
This is line 2
This is line 3
""")

# i) Formatted output with alignment
print("\nFormatted alignment:")
print(f"{'Name':<15} {'Age':>5} {'Salary':>10}")
print(f"{'Alice':<15} {25:>5} {50000:>10}")
print(f"{'Bob':<15} {30:>5} {60000:>10}")


# ============================================================================
# 6. USER INPUT - GETTING INPUT FROM USERS
# ============================================================================

print("\n" + "="*70)
print("USER INPUT - GETTING INPUT FROM USERS")
print("="*70)

# Note: Uncomment to test interactive input
# In this example, we'll demonstrate the syntax with comments

print("\nInput methods:")

# a) Basic input (returns string)
# user_input = input("Enter your name: ")
# print(f"You entered: {user_input}")

print("Example: user_input = input('Enter your name: ')")

# b) Input with type conversion (int)
# age_input = input("Enter your age: ")
# age = int(age_input)
# OR
# age = int(input("Enter your age: "))

print("Example: age = int(input('Enter your age: '))")

# c) Input with type conversion (float)
# height = float(input("Enter your height in meters: "))

print("Example: height = float(input('Enter your height in meters: '))")

# d) Multiple inputs
# first_name, last_name = input("Enter first and last name (comma-separated): ").split(",")

print("Example: first_name, last_name = input('...').split(',')")

# Demonstration with pre-set values (for non-interactive demonstration)
demo_name = "Emily"
demo_age = 22
demo_height = 1.65

print(f"\nDemo: Name: {demo_name}, Age: {demo_age}, Height: {demo_height}m")


# ============================================================================
# 7. TYPE CONVERSION / TYPE CASTING
# ============================================================================

print("\n" + "="*70)
print("TYPE CONVERSION / TYPE CASTING")
print("="*70)

# String to Integer
string_number = "123"
converted_to_int = int(string_number)
print(f"\nString to Int: '{string_number}' -> {converted_to_int} (Type: {type(converted_to_int)})")

# String to Float
string_decimal = "3.14"
converted_to_float = float(string_decimal)
print(f"String to Float: '{string_decimal}' -> {converted_to_float} (Type: {type(converted_to_float)})")

# Integer to String
number = 456
converted_to_string = str(number)
print(f"Int to String: {number} -> '{converted_to_string}' (Type: {type(converted_to_string)})")

# Float to Integer (truncates decimal)
decimal_num = 9.8
converted_to_int_from_float = int(decimal_num)
print(f"Float to Int: {decimal_num} -> {converted_to_int_from_float} (Type: {type(converted_to_int_from_float)})")

# Integer to Float
whole_number = 10
converted_to_float_from_int = float(whole_number)
print(f"Int to Float: {whole_number} -> {converted_to_float_from_int} (Type: {type(converted_to_float_from_int)})")

# Boolean to Integer
bool_value = True
converted_bool_to_int = int(bool_value)
print(f"Bool to Int: {bool_value} -> {converted_bool_to_int}")

# List to Tuple
my_list = [1, 2, 3, 4, 5]
converted_to_tuple = tuple(my_list)
print(f"List to Tuple: {my_list} -> {converted_to_tuple}")

# String to List
string_to_list = "hello"
converted_string_to_list = list(string_to_list)
print(f"String to List: '{string_to_list}' -> {converted_string_to_list}")


# ============================================================================
# 8. OPERATORS - ALL TYPES
# ============================================================================

print("\n" + "="*70)
print("OPERATORS")
print("="*70)

# Arithmetic Operators
print("\nArithmetic Operators:")
a = 20
b = 3

print(f"a = {a}, b = {b}")
print(f"Addition (+):       {a} + {b} = {a + b}")
print(f"Subtraction (-):    {a} - {b} = {a - b}")
print(f"Multiplication (*): {a} * {b} = {a * b}")
print(f"Division (/):       {a} / {b} = {a / b}")
print(f"Floor Division (//): {a} // {b} = {a // b}")
print(f"Modulus (%):        {a} % {b} = {a % b}")
print(f"Exponentiation (**): {a} ** {b} = {a ** 3}")

# Comparison Operators
print("\nComparison Operators:")
x = 10
y = 20

print(f"x = {x}, y = {y}")
print(f"Equal (==):         {x} == {y} is {x == y}")
print(f"Not Equal (!=):     {x} != {y} is {x != y}")
print(f"Greater Than (>):   {x} > {y} is {x > y}")
print(f"Less Than (<):      {x} < {y} is {x < y}")
print(f"Greater or Equal (>=): {x} >= {y} is {x >= y}")
print(f"Less or Equal (<=): {x} <= {y} is {x <= y}")

# Logical Operators
print("\nLogical Operators:")
condition1 = True
condition2 = False

print(f"condition1 = {condition1}, condition2 = {condition2}")
print(f"AND (and):  {condition1} and {condition2} = {condition1 and condition2}")
print(f"OR (or):    {condition1} or {condition2} = {condition1 or condition2}")
print(f"NOT (not):  not {condition1} = {not condition1}")

# Assignment Operators
print("\nAssignment Operators:")
num = 10
print(f"Initial value: num = {num}")

num += 5  # num = num + 5
print(f"After += 5:  num = {num}")

num -= 3  # num = num - 3
print(f"After -= 3:  num = {num}")

num *= 2  # num = num * 2
print(f"After *= 2:  num = {num}")

num //= 4  # num = num // 4
print(f"After //= 4: num = {num}")

# Membership Operators
print("\nMembership Operators:")
fruits = ["apple", "banana", "orange"]
print(f"fruits = {fruits}")
print(f"'apple' in fruits: {'apple' in fruits}")
print(f"'grape' in fruits: {'grape' in fruits}")
print(f"'banana' not in fruits: {'banana' not in fruits}")

# Identity Operators
print("\nIdentity Operators:")
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(f"list1 = {list1}")
print(f"list2 = {list2}")
print(f"list3 = list1")
print(f"list1 is list3: {list1 is list3}")
print(f"list1 is list2: {list1 is list2}")
print(f"list1 == list2: {list1 == list2}")
print(f"list1 is not list2: {list1 is not list2}")

# Operator Precedence
print("\nOperator Precedence:")
result1 = 10 + 5 * 2
print(f"10 + 5 * 2 = {result1} (multiplication first)")

result2 = (10 + 5) * 2
print(f"(10 + 5) * 2 = {result2} (parentheses first)")


# ============================================================================
# 9. CONDITIONAL STATEMENTS
# ============================================================================

print("\n" + "="*70)
print("CONDITIONAL STATEMENTS")
print("="*70)

# a) Simple if statement
print("\na) Simple if statement:")
age = 18
if age >= 18:
    print(f"Age {age}: You are an adult")

# b) if-else statement
print("\nb) if-else statement:")
score = 75
if score >= 80:
    print(f"Score {score}: Grade A")
else:
    print(f"Score {score}: Not an A")

# c) if-elif-else statement (multi-way branching)
print("\nc) if-elif-else statement:")
marks = 85

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "F"

print(f"Marks: {marks}, Grade: {grade}")

# d) Nested if statements
print("\nd) Nested if statements:")
temperature = 25
humidity = 60

if temperature > 20:
    if humidity > 50:
        print(f"Temperature: {temperature}°C, Humidity: {humidity}% - Warm and humid")
    else:
        print(f"Temperature: {temperature}°C, Humidity: {humidity}% - Warm and dry")
else:
    print(f"Temperature: {temperature}°C - It's cold")

# e) Conditional with logical operators
print("\ne) Conditional with logical operators:")
time_of_day = 14
day_of_week = "Saturday"

if time_of_day >= 9 and time_of_day <= 17:
    print(f"It's {time_of_day}:00 - Working hours")

if day_of_week == "Saturday" or day_of_week == "Sunday":
    print(f"{day_of_week} - Weekend!")

# f) Ternary conditional operator
print("\nf) Ternary conditional operator:")
age_val = 25
status = "Adult" if age_val >= 18 else "Minor"
print(f"Age: {age_val}, Status: {status}")


# ============================================================================
# 10. CONTROL STATEMENTS / LOOPS
# ============================================================================

print("\n" + "="*70)
print("CONTROL STATEMENTS / LOOPS")
print("="*70)

# a) for loop - iterating over range
print("\na) for loop with range():")
print("Counting from 1 to 5:")
for i in range(1, 6):
    print(f"  {i}")

# b) for loop with step
print("\nb) for loop with step:")
print("Counting from 0 to 10 by 2s:")
for i in range(0, 11, 2):
    print(f"  {i}", end=" ")
print()  # newline

# c) for loop iterating over list
print("\nc) for loop iterating over list:")
colors = ["red", "green", "blue", "yellow"]
print("Colors:")
for color in colors:
    print(f"  - {color}")

# d) for loop with enumerate (index and value)
print("\nd) for loop with enumerate():")
print("Color list with indices:")
for index, color in enumerate(colors):
    print(f"  {index}: {color}")

# e) for loop iterating over dictionary
print("\ne) for loop iterating over dictionary:")
student = {"name": "John", "age": 20, "gpa": 3.8}
print("Student information:")
for key, value in student.items():
    print(f"  {key}: {value}")

# f) Nested for loops
print("\nf) Nested for loops (multiplication table):")
print("Times table (1-3):")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i*j}", end="  ")
    print()

# g) while loop
print("\ng) while loop:")
print("Counting from 5 to 1:")
counter = 5
while counter > 0:
    print(f"  {counter}")
    counter -= 1

# h) while loop with condition
print("\nh) while loop with condition:")
user_input_demo = ""
attempts = 0
max_attempts = 3

# Simulating user attempts
print("Simulated login attempts:")
while attempts < max_attempts:
    attempts += 1
    print(f"  Attempt {attempts}: Failed - Try again")
print(f"  Maximum attempts reached: {attempts}")

# i) break statement
print("\ni) break statement (exit loop early):")
print("Searching for 'stop' in list:")
items = ["go", "run", "jump", "stop", "continue"]
for item in items:
    if item == "stop":
        print(f"  Found '{item}' - Breaking out of loop")
        break
    print(f"  {item}")

# j) continue statement
print("\nj) continue statement (skip to next iteration):")
print("Skipping even numbers (1-10):")
for num in range(1, 11):
    if num % 2 == 0:
        continue  # Skip even numbers
    print(f"  {num}", end=" ")
print()  # newline

# k) for-else statement
print("\nk) for-else statement:")
print("Searching for 15 in range 1-10:")
for num in range(1, 11):
    if num == 15:
        print(f"  Found {num}")
        break
else:
    print("  Number not found in range 1-10")

# l) while-else statement
print("\nl) while-else statement:")
count = 0
print("Counting to 3:")
while count < 3:
    print(f"  {count}")
    count += 1
else:
    print("  Loop completed successfully")


# ============================================================================
# 11. STRING OPERATIONS AND CHARACTER HANDLING
# ============================================================================

print("\n" + "="*70)
print("STRING OPERATIONS AND CHARACTER HANDLING")
print("="*70)

# String concatenation
print("\nString concatenation:")
first_part = "Hello"
second_part = "World"
full_string = first_part + " " + second_part
print(f"'{first_part}' + '{second_part}' = '{full_string}'")

# String repetition
print("\nString repetition:")
repeated_string = "Ha" * 3
print(f"'Ha' * 3 = '{repeated_string}'")

# String indexing
print("\nString indexing:")
text = "Python"
print(f"Text: '{text}'")
print(f"First character: {text[0]}")
print(f"Last character: {text[-1]}")

# String slicing
print("\nString slicing:")
print(f"text[0:3] = '{text[0:3]}'")
print(f"text[3:] = '{text[3:]}'")
print(f"text[::2] = '{text[::2]}'")

# String methods
print("\nString methods:")
sentence = "Python is awesome"
print(f"Original: '{sentence}'")
print(f"Upper: '{sentence.upper()}'")
print(f"Lower: '{sentence.lower()}'")
print(f"Replace: '{sentence.replace('awesome', 'great')}'")
print(f"Split: {sentence.split()}")

# Character type checking
print("\nCharacter type checking:")
test_char = 'a'
print(f"'{test_char}'.isalpha(): {test_char.isalpha()}")
print(f"'{test_char}'.isupper(): {test_char.isupper()}")
print(f"'{test_char}'.islower(): {test_char.islower()}")

test_digit = '5'
print(f"'{test_digit}'.isdigit(): {test_digit.isdigit()}")


# ============================================================================
# 12. COMPREHENSIVE EXAMPLE - STUDENT GRADE SYSTEM
# ============================================================================

print("\n" + "="*70)
print("COMPREHENSIVE EXAMPLE - STUDENT GRADE SYSTEM")
print("="*70)
print("\nThis example demonstrates all concepts together:")
print()

# Constants
MIN_PASSING_SCORE = 60
MAX_SCORE = 100

# Variables and initialization
student_name = "Alice Johnson"
subject = "Mathematics"
obtained_marks = 85

# Type conversion simulation
marks_percentage = float(obtained_marks)

# Conditional statements to determine grade
if obtained_marks >= 90:
    grade = "A"
    description = "Excellent"
elif obtained_marks >= 80:
    grade = "B"
    description = "Good"
elif obtained_marks >= 70:
    grade = "C"
    description = "Fair"
elif obtained_marks >= MIN_PASSING_SCORE:
    grade = "D"
    description = "Pass"
else:
    grade = "F"
    description = "Fail"

# Check if passed
is_passed = obtained_marks >= MIN_PASSING_SCORE

# Display results using f-string formatting
print(f"Student: {student_name}")
print(f"Subject: {subject}")
print(f"Marks: {obtained_marks}/{MAX_SCORE}")
print(f"Grade: {grade} ({description})")
print(f"Status: {'PASSED' if is_passed else 'FAILED'}")

# Loop through score ranges
print("\nScore ranges and grades:")
score_ranges = [
    (90, 100, "A", "Excellent"),
    (80, 89, "B", "Good"),
    (70, 79, "C", "Fair"),
    (60, 69, "D", "Pass"),
    (0, 59, "F", "Fail")
]

for min_score, max_score, score_grade, grade_desc in score_ranges:
    if min_score <= obtained_marks <= max_score:
        print(f"  {min_score:>3}-{max_score:<3}: {score_grade} - {grade_desc} <-- You are here")
    else:
        print(f"  {min_score:>3}-{max_score:<3}: {score_grade} - {grade_desc}")


# ============================================================================
# 13. BEST PRACTICES SUMMARY
# ============================================================================

print("\n" + "="*70)
print("BEST PRACTICES SUMMARY")
print("="*70)

best_practices = """
1. NAMING CONVENTIONS:
   - Use snake_case for variables and functions
   - Use PascalCase for class names
   - Use UPPER_CASE for constants
   - Use descriptive, meaningful names
   - Avoid single-letter variables (except in loops)

2. COMMENTS:
   - Write clear, concise comments
   - Explain the 'why', not just the 'what'
   - Keep comments updated with code
   - Use docstrings for functions/modules

3. CODE ORGANIZATION:
   - Use consistent indentation (4 spaces recommended)
   - Group related code together
   - Break long lines for readability
   - Use blank lines to separate logical sections

4. DATA TYPES:
   - Choose appropriate data types for your data
   - Be aware of type conversions
   - Use immutable types where possible
   - Validate user input before type conversion

5. CONDITIONALS:
   - Avoid deeply nested if statements
   - Use logical operators for complex conditions
   - Consider using ternary operators for simple cases
   - Prefer clarity over cleverness

6. LOOPS:
   - Use appropriate loop type (for vs while)
   - Use enumerate() when you need index
   - Break or continue for early exits when needed
   - Avoid infinite loops

7. INPUT/OUTPUT:
   - Always validate user input
   - Handle errors gracefully
   - Use meaningful prompts for input
   - Format output for readability

8. PERFORMANCE:
   - Avoid unnecessary type conversions
   - Use list comprehensions instead of loops when appropriate
   - Be aware of string concatenation in loops
   - Profile code for bottlenecks

9. DOCUMENTATION:
   - Add docstrings to functions and modules
   - Use type hints (in Python 3.5+)
   - Keep documentation updated
   - Follow PEP 8 guidelines

10. TESTING:
    - Test edge cases and boundary conditions
    - Validate all user inputs
    - Test type conversions
    - Test loop exit conditions
"""

print(best_practices)

print("="*70)
print("END OF COMPREHENSIVE PYTHON BASICS GUIDE")
print("="*70)
