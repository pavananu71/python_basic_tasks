
# ------------------------------------------

# Program 1
print("Hello World")

# Program 2
x = 10
print(x)

# Program 3
if 5 > 2:
    print("Five is greater than two")

# Program 4
for i in range(5):
    print(i)

# Program 5
name = "Pavan"
print(name)

# ------------------------------------------
# 2. Print Name, Age, and City
# ------------------------------------------

name = "Pavanmani"
age = 22
city = "Hyderabad"

print("Name:", name)
print("Age:", age)
print("City:", city)

# ------------------------------------------
# 3. Missing Colon Example (Fixed)
# ------------------------------------------

if age >= 18:
    print("Eligible to vote")

# ------------------------------------------
# 4. If Statement for Adult
# ------------------------------------------

age = 20

if age >= 18:
    print("Adult")

# ------------------------------------------
# 5. For Loop (1 to 5)
# ------------------------------------------

for i in range(1, 6):
    print(i)

# ------------------------------------------
# 6. Incorrect Indentation (Fixed)
# ------------------------------------------

number = 10

if number > 5:
    print("Number is greater than 5")

# ------------------------------------------
# 7. Single-Line Comments
# ------------------------------------------

# Store first number
a = 10

# Store second number
b = 20

# Print sum
print(a + b)

# ------------------------------------------
# 8. Multi-Line Comment
# ------------------------------------------

"""
This program demonstrates
the use of a multi-line comment
in Python.
"""

print("Multi-line comment example")

# ------------------------------------------
# 9. Function with Docstring
# ------------------------------------------

def greet():
    """This function prints a greeting message."""
    print("Hello Everyone")

greet()

# ------------------------------------------
# 10. Case Sensitivity Variables
# ------------------------------------------

name = "Python"
Name = "Java"
NAME = "C++"

print(name)
print(Name)
print(NAME)

# ------------------------------------------
# 11. Identifiers that Differ by Case
# ------------------------------------------

student = "Ram"
Student = "Shyam"
STUDENT = "Mohan"

print(student)
print(Student)
print(STUDENT)

# ------------------------------------------
# 12. Variables for Name, Age, Salary
# ------------------------------------------

name = "Pavan"
age = 22
salary = 30000

print(name)
print(age)
print(salary)

# ------------------------------------------
# 13. Swap Two Variables Without Third Variable
# ------------------------------------------

x = 10
y = 20

x, y = y, x

print("x =", x)
print("y =", y)

# ------------------------------------------
# 14. Multiple Assignment
# ------------------------------------------

a = b = c = 100
print(a, b, c)

x, y, z = 1, 2, 3
print(x, y, z)

# ------------------------------------------
# 15. Valid and Invalid Variable Names
# ------------------------------------------

print("10 Valid Variable Names:")
valid = [
    "name",
    "age1",
    "_total",
    "first_name",
    "student123",
    "salary",
    "marks",
    "python_course",
    "num1",
    "a"
]

for item in valid:
    print(item)

print("\n10 Invalid Variable Names:")
invalid = {
    "1name": "Starts with a number",
    "first-name": "Contains hyphen",
    "my name": "Contains space",
    "class": "Keyword",
    "for": "Keyword",
    "@age": "Contains special character",
    "total$": "Contains special character",
    "2student": "Starts with number",
    "import": "Keyword",
    "first.name": "Contains dot"
}

for key, value in invalid.items():
    print(key, "-", value)

# ------------------------------------------
# 16. isidentifier() Examples
# ------------------------------------------

print("student1".isidentifier())
print("1student".isidentifier())
print("first_name".isidentifier())
print("first-name".isidentifier())

# ------------------------------------------
# 17. keyword.iskeyword() Examples
# ------------------------------------------

import keyword

print(keyword.iskeyword("for"))
print(keyword.iskeyword("if"))
print(keyword.iskeyword("class"))
print(keyword.iskeyword("total"))

# ------------------------------------------
# 18. Mixed Practice Program
# ------------------------------------------

# Student information
student_name = "Pavan"
student_age = 22

if student_age >= 18:
    print(student_name, "is an Adult")

# ------------------------------------------
# 19. Faulty Program - 10 Common Mistakes
# ------------------------------------------

"""
1. Missing parentheses in print statement.
2. Missing colon after if statement.
3. Wrong indentation.
4. Variable starts with number.
5. Using keyword as variable name.
6. Missing quotes around string.
7. Unclosed parentheses.
8. Unclosed quotation marks.
9. Incorrect assignment operator.
10. Misspelled function names.
"""

# ------------------------------------------
# 20. Why Python is Case-Sensitive
# ------------------------------------------

print("Python is case-sensitive.")

name = "Pavan"
Name = "Sai"

print(name)
print(Name)

# name and Name are treated as different variables.