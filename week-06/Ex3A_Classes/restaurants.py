# Exercise 3.A Working with Classes
# Lab 1: Creating a Class for Restaurants

'''This class contains the restaurant name and the type of food they serve'''
class Restaurant:
    def __init__(self, rest_name, food_type):
        self.rest_name = rest_name
        self.food_type = food_type

    def describe_rest(self): # returns restaurant name and food it serves for every object
        print(f"{self.rest_name} serves {self.food_type}.")

    def rest_open(self):
        print(f"{self.rest_name} is open.")

rest1 = Restaurant("Avra", "Mediterranean food")
rest2 = Restaurant("Cka ka qellu", "Albanian food")
rest3 = Restaurant("Wingstop", "Wings")

# Method Calls
rest1.describe_rest()
rest1.rest_open()

rest2.describe_rest()
rest2.rest_open()

rest3.describe_rest()
rest3.rest_open()