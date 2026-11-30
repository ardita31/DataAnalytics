# Ex 2B Functions
# LAB 3 

import random 
import math
import statistics

vals_1_100 = range(1,100)
vals_sample = random.sample(vals_1_100, 75)
vals_choices = random.choices(vals_1_100, k= 200)
radius = random.randint(3, 10)
pi = math.pi

# _Experimenting with a subset of integers 1-100:
# Sum of 75 sample values from 1 to 100: ____
# Average of 75 sample values: ____
# Median of 75 sample values: ___

sum_sample = sum(vals_sample)
avg_sample = statistics.mean(vals_sample)
median_sample = statistics.median(vals_sample)

print(
    f"_Experimenting with a subset of integers 1-100:\n"
    f"Sum of 75 sample values from 1 to 100: {sum_sample}\n"
    f"Average of 75 sample values: {avg_sample:.2f}\n"
    f"Median of 75 sample values: {median_sample}"
)

# _Experimenting with a superset of 200 values, integers 1-100:
# Average of 200 values: ____
# Median of 200 values: ____
# Mode of 200 values: ____
# Standard deviation of 200 values: ____
# Variance of 200 values: ____

avg_value = statistics.mean(vals_choices)
med_value = statistics.median(vals_choices)
mode_value = statistics.mode(vals_choices)
stdev_value = statistics.stdev(vals_choices)
var_value = statistics.variance(vals_choices)

print(
    f"_Experimenting with a superset of 200 values, integers 1-100:\n"
    f"Average of 200 values: {avg_value:.2f}\n"
    f"Median of 200 values: {med_value}\n"
    f"Mode of 200 values: {mode_value}\n"
    f"Standard deviation of 200 values: {stdev_value:.2f}\n"
    f"Variance of 200 values: {var_value:.2f}"
)

# _Modeling a random circle:
# Radius = __, area = ____ (rounded up to the nearest integer)
# Radius = __, area = ____ (rounded down to the nearest integer)

circle_area = (pi * radius ** 2)
rounded_up = math.ceil(circle_area)
# .ceil rounds it up
rounded_down = math.floor(circle_area)
# using .floor rounds it down

print(
      f"_Modeling a random circle:\n"
      f"Radius = {radius}, area = {rounded_up} (rounded up to the nearest integer)\n"
      f"Radius = {radius}, area = {rounded_down} (rounded down to the nearest integer)"
)
