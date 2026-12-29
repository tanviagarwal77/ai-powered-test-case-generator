
# Day 1 - Python Fundamentals

# 1. Variables and data types

name = "Tanvi"
experience = 14
learning_ai = True

print("Name:", name)
print("Experience:", experience)
print("Learning AI:", learning_ai)


# 2. List - similar to Java ArrayList

skills = [
    "Java",
    "Selenium",
    "Playwright",
    "Python",
    "LLM"
]

print("\nMy technical skills:")

for skill in skills:
    print(skill)


# 3. Dictionary - similar to Java HashMap

employee = {
    "name": "Tanvi",
    "experience": 14,
    "role": "SDET"
}

print("\nEmployee Profile:")
print(employee)


# 4. Function - similar to Java method

def introduce(name, experience):
    return f"I am {name} with {experience} years of experience."


message = introduce("Tanvi", 14)

print("\nIntroduction:")
print(message)


# 5. Conditional statements

if experience >= 10:
    print("Senior Engineer")
else:
    print("Junior Engineer")
