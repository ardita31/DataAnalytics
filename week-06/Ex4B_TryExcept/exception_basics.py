# -----------------------------------------------
# Ex.4B Working with exceptions
# -----------------------------------------------

# LAB 1

# ValueError (right type, wrong value)
# int("hello")
try:
    number = int("hello")
except ValueError:
    print("ValueError: 'hello' can't be converted to an integer.")
else:
    print(f"Result: {number}")
finally:
    print("Let's try another one!\n")

# NameError (using a variable that doesnt exist)
# print(favorite_food)
#try:
    # result = favorite_food
#except NameError:
    # print("NameError: 'favorite_food' has not been defined.")
#else:
    # print(f"Result: {result}")
#finally:
    # print("Let's try another one!\n")

# TypeError (an operation on incompatible data types)
# "Age: " + 25
try:
    message = "Age: " + 25
except TypeError:
    print("TypeError: can't add a string and an integer.")
else:
    print(f"Result: {message}")
finally:
    print("Let's try another one!\n")

# SyntaxError (Code is unreadable)
# print("hello" # Python checks the syntax of the whole file before running any of it, so a syntax error stops everything, 
# and the try block never gets a chance to run.
try:
    result = eval('print("hello"')
except SyntaxError:
    print("SyntaxError: the code is missing a closing parenthesis.")
else:
    print(f"Result: {result}")
finally:
    print("Let's try another one!\n")