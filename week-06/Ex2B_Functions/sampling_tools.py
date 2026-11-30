# Exercise 2B Using Library Functions
# LAB 1

import random 

products = ['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Webcam',
'Headset', 'Docking Station', 'USB Hub', 'Desk Lamp', 'Surge Protector']

# Product of the day 
product_of_day = random.choice(products)
print(f"Product of the day: {product_of_day}")

# Usability survey
distinct_products = random.sample(products, k=3)
print(f"Fill out the survey for the following products: {distinct_products}")

# Presentation random order
random.shuffle(products)
print(f"All products: {products}")

# Simulated DAily Transaction Count
simulated_transaction = random.randint(50, 300)
print(f"Randomly selected transaction count: {simulated_transaction}")