# Exercise 0: Example

# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.

# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"

print()
print("==========================================================================")
print()


def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print_greeting()


print()
print("==========================================================================")
print()


def check_letter():
    letter = 'b'  # change to test

    if letter.lower() == 'a':
        print(f"The letter {letter} is a vowel.")
    elif letter.lower() == 'e':
        print(f"The letter {letter} is a vowel.")
    elif letter.lower() == 'i':
        print(f"The letter {letter} is a vowel.")
    elif letter.lower() == 'o':
        print(f"The letter {letter} is a vowel.")
    elif letter.lower() == 'u':
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")

check_letter()


print()
print("==========================================================================")
print()


def check_even_or_odd():
    num = 7  # change to test

    # your logic here
    if num % 2 == 0:
      print(f"{num} is even.")
    else:
      print(f"{num} is odd.")

check_even_or_odd()


print()
print("==========================================================================")
print()


def check_temperature():
    temp_c = 32  # change to test

    # your logic here
    if temp_c < 15:
        print('Cold')
    elif temp_c >= 15 and temp_c <= 29:
        print('Warm')
    else:
        print('Hot')

check_temperature()


print()
print("==========================================================================")
print()


def apply_discount():
    amount = 72.500  # change to test
    discount_rate = 0.10

    # your logic here
    if amount >= 50:
        finalPrice = amount - discount_rate
        print(f"Final price after discount: {finalPrice}")
    else:
        print('No Discount')

apply_discount()


print()
print("==========================================================================")
print()


def determine_time_of_day():
    hour = 4  # 0-23, change to test

    # your logic here
    if hour >= 5 and hour <= 11:
        print('Morning')
    elif hour >= 12 and hour <= 16:
        print('Afternoon')
    elif hour >= 17 and hour <= 20:
        print('Evening')
    elif (hour >= 21 and hour <= 23) or (hour >= 0 and hour <= 4):
        print('Night')
    else:
        print("Invalid hour: use 0-23")

determine_time_of_day()


print()
print("==========================================================================")
print()


def check_grade():
    score = 101  # change to test

    # your logic here
    if score >= 90 and score <= 100:
        print('A')
    elif score >= 80 and score <= 89:
        print('B')
    elif score >= 70 and score <= 79:
        print('C')
    elif score >= 60 and score <= 69:
        print('D')
    elif score >= 0 and score < 60:
        print('F')
    else:
        print("Invalid score: use 0-100")

check_grade()


print()
print("==========================================================================")
print()