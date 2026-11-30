# Ex 2C. Creating and Calling Functions
# Lab 2

def display_mailing_label(name, address, city, state, zip):
    return(
        (f"{name}\n{address}\n{city}, {state} {zip}")
    )

name = input("Enter name: ").title()
address = input("Enter address: ")
city = input("Enter city: ").title()
state = input("Enter state: ").upper()
zip = input("Enter Zipcode: ")

print(display_mailing_label(name, address, city, state, zip))

# Output
# Enter name: ardita mrapshtija
# Enter address: 404 E 69th St
# Enter city: new york
# Enter state: ny
# Enter Zipcode: 10021
# Ardita Mrapshtija
# 404 E 69th St
# New York NY 10021

def add_numbers(*numbers):
    result = sum(numbers) 
    equation = " + ".join(str(n) for n in numbers) # str(n) for n in numbers turns each number into text 
    # (.join() only works with strings), and " + ".join(...) glues them together with " + " between each one.
    print(f"{equation} = {result}") 

add_numbers(5)
add_numbers(7,12)
add_numbers(6,7,13)



def display_receipt(total_due, amount_paid):
    change = amount_paid - total_due
    print(f"Total Due: ${total_due:.2f}")
    print(f"Amount Paid: ${amount_paid:.2f}")
    if change >= 0:
        print(f"Change Due: ${change:.2f}")
    else:
        print(f"Balance Due: ${-change:.2f}")

# Bonus 
def display_receipt_multi(amount_paid, *amounts_due): # * in front of a parameter tells Python to collect all the remaining 
    # arguments into one group, however many there are.
    display_receipt(sum(amounts_due), amount_paid)


display_receipt(42.50, 50)
print()

display_receipt(42.50, 42.50)
display_receipt_multi(100, 25.00, 40.50, 19.99)
print()
