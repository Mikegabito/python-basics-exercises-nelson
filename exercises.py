# TASK 1 – VARIABLE 1
name = "Nelson"
age = 48
is_student = True

print("TASK 1:")
print(name)
print(age)
print(is_student)


# TASK 2 – VARIABLE 2
country = "Italy"
population = 59000000
is_eu_member = True

print("TASK 2:")
print(f"{country} has a population of {population} and EU member: {is_eu_member}")

# TASK 3 – VARIABLE 3
num1 = 12
num2 = 5

print("TASK 3:")
print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Quotient:", num1 / num2)

# TASK 4 – VARIABLE 4
first_name = "Nelson"
last_name = "Maida"
full_name = first_name + " " + last_name

print("TASK 4:")
print("Full name:", full_name)

# TASK 5 – VARIABLE 5
product_price = 19.99
product_quantity = 3
total_cost = product_price * product_quantity

print("TASK 5:")
print("Total cost:", total_cost)

# TASK 6 – VARIABLE 6
radius = 4
pi = 3.14159
circle_area = pi * (radius ** 2)

print("TASK 6:")
print("Radius:", radius)
print("Area of circle:", circle_area)

# TASK 7 – VARIABLE 7
birth_year = 1977
current_year = 2025
calculated_age = current_year - birth_year

print("TASK 7:")
print("Age:", calculated_age)

# TASK 8 – VARIABLE 8 (Celsius to Fahrenheit)
celsius = 25
fahrenheit = (celsius * 9/5) + 32

print("TASK 8:")
print(f"{celsius}°C is {fahrenheit}°F")

# TASK 9 – VARIABLE 9 (km to meters)
kilometers = 10
meters = kilometers * 1000

print("TASK 9:")
print(f"{kilometers} km is {meters} meters")

# TASK 10 – VARIABLE 10 (monthly to yearly salary)
monthly_salary = 2000
yearly_salary = monthly_salary * 12

print("TASK 10:")
print("Yearly salary:", yearly_salary)


# TASK 11 – METHODS 1
def square_number(n):
    """Return the square of a number."""
    return n * n

print("TASK 11:")
print("Square of 5:", square_number(5))

# TASK 12 – METHODS 2
def print_name_and_age(person_name, person_age):
    """Print a formatted sentence with name and age."""
    print(f"My name is {person_name} and I am {person_age} years old.")

print("TASK 12:")
print_name_and_age("Nelson", 48)


def multiply_two_numbers(a, b):
    """Return the product of two numbers."""
    return a * b

print("TASK 13:")
print("3 * 7 =", multiply_two_numbers(3, 7))


# TASK 14 – METHODS 4
def is_even(number):
    """Return True if number is even, False if odd."""
    return number % 2 == 0

print("TASK 14:")
n = 10
print(n, "is even?", is_even(n))

# TASK 15 – METHODS 5
def largest_of_three(a, b, c):
    """Return the largest of three numbers."""
    return max(a, b, c)

print("TASK 15:")
print("Largest of (3, 9, 5):", largest_of_three(3, 9, 5))

# TASK 16 – STRING MANIPULATION
text = " Python programming is awesome! "

print("TASK 16:")
stripped_text = text.strip()
print("Stripped:", stripped_text)

length_text = len(stripped_text)
print("Length:", length_text)

upper_text = stripped_text.upper()
print("Uppercase:", upper_text)

replaced_text = stripped_text.replace("awesome", "powerful")
print("Replaced:", replaced_text)

# TASK 17 – ADVANCED STRING MANIPULATION
email = "student@example.com"

print("TASK 17:")
username = email.split("@")[0]
domain = email.split("@")[1]

print(f"Email: {email}")
print(f"Username: {username}")
print(f"Domain: {domain}")


# TASK 18 – x and y with operators
x = 15
y = 4

print("TASK 18:")
print("x + y =", x + y)
print("x - y =", x - y)
print("x * y =", x * y)
print("x / y =", x / y)
print("x % y =", x % y)

# TASK 19 – Counter variable
counter = 0
counter += 1
counter += 1
counter += 1
counter -= 1
counter -= 1

print("TASK 19:")
print("Final counter value:", counter)

# TASK 20 – FREE EXERCISE
# Mini program combining variables, methods, strings, and math.

def bmi_calculator(name, height_m, weight_kg):
    """Return a simple formatted BMI message."""
    bmi = weight_kg / (height_m ** 2)
    return f"{name}, your BMI is {bmi:.2f}"

print("TASK 20:")
user_name = "Nelson"
user_height = 1.75
user_weight = 90

bmi_message = bmi_calculator(user_name, user_height, user_weight)
print(bmi_message)
