class Restaurant:
    def __init__(self, rest_name, food_type):
        self.rest_name = rest_name
        self.food_type = food_type
        self.number_served = 0
        self.customer_ratings = []

    def describe_rest(self): # returns restaurant name and food it serves for every object
        print(f"{self.rest_name} serves {self.food_type}.")

    def rest_open(self):
        print(f"{self.rest_name} is open.")

    def add_num_served(self):
        customers = int(input("Customeres served today: "))
        self.number_served += customers
    def print_num_served(self):
        print(f"{self.rest_name} has served {self.number_served} customers today.")

    def add_ratings(self):
        rating =int(input("Rate your experience from 1-5 (5 being excellent): "))
        if 1 <= rating <= 5:
            self.customer_ratings.append(rating)
            avg = sum(self.customer_ratings) / len(self.customer_ratings)
            print(f"Your rating was {rating}.")
            print(f"The average rating for this restaurant is {avg:.2f}.")
        else:
            print("Please enter a rating from 1-5.")


rest1 = Restaurant("Avra", "Mediterranean food")
rest2 = Restaurant("Cka ka qellu", "Albanian food")
rest3 = Restaurant("Wingstop", "Wings")

# Method Calls
print("----Restaurant 1----")
rest1.describe_rest()
rest1.rest_open()
rest1.add_num_served()
rest1.print_num_served()
rest1.add_ratings()
rest1.add_ratings()
rest1.add_ratings()
print()

print("----Restaurant 2----")
rest2.describe_rest()
rest2.rest_open()
rest2.add_num_served()
rest2.print_num_served()
rest2.add_ratings()
rest2.add_ratings()
rest2.add_ratings()
print()

print("----Restaurant 3----")
rest3.describe_rest()
rest3.rest_open()
rest3.add_num_served()
rest3.print_num_served()
rest3.add_ratings()
rest3.add_ratings()
rest3.add_ratings()
print()

# Output
'''
----Restaurant 1----
Avra serves Mediterranean food.
Avra is open.
Customeres served today: 50
Avra has served 50 customers today.
Rate your experience from 1-5 (5 being excellent): 4
Your rating was 4.
The average rating for this restaurant is 4.00.
Rate your experience from 1-5 (5 being excellent): 5
Your rating was 5.
The average rating for this restaurant is 4.50.
Rate your experience from 1-5 (5 being excellent): 1
Your rating was 1.
The average rating for this restaurant is 3.33.

----Restaurant 2----
Cka ka qellu serves Albanian food.
Cka ka qellu is open.
Customeres served today: 30
Cka ka qellu has served 30 customers today.
Rate your experience from 1-5 (5 being excellent): 5
Your rating was 5.
The average rating for this restaurant is 5.00.
Rate your experience from 1-5 (5 being excellent): 6
Please enter a rating from 1-5.
Rate your experience from 1-5 (5 being excellent): 4
Your rating was 4.
The average rating for this restaurant is 4.50.

----Restaurant 3----
Wingstop serves Wings.
Wingstop is open.
Customeres served today: 40
Wingstop has served 40 customers today.
Rate your experience from 1-5 (5 being excellent): 5
Your rating was 5.
The average rating for this restaurant is 5.00.
Rate your experience from 1-5 (5 being excellent): 5
Your rating was 5.
The average rating for this restaurant is 5.00.
Rate your experience from 1-5 (5 being excellent): 5
Your rating was 5.
The average rating for this restaurant is 5.00.
'''