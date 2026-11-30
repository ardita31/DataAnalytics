# ---------------------------------------
# Lab 1: File Handling - Reading a File
# ---------------------------------------

# a) Open about_me.txt in read mode ("r")
# file = open("about_me.txt", "r")

# b) Read the whole file into one string and print it
# print(file.read())

# c) Close the file to release it
# file.close()

f = open("about_me.txt", "r")

# print(f.read(50))   # first 50 characters
# print(f.read(50))   # the NEXT 50 characters, picking up where the first stopped


# print(f.readline(10))   # up to 10 characters of the first line
# print(f.readline())     # the REST of that same line

#for i in range(1, 5):   # runs 4 times
#    print(f.readline())  # each call reads the next full line

# print(f.readlines(1))    # a) first full line, as a list
# print(f.readlines(1))    # b) the next full line
# print(f.readlines(10))   # c) still just one line: it's already over 10 characters. It always completes ful lines, even if it reads >10 chars.
# Commenting out the first two readlines(1) statements and running readlines(10) twice:
# The first readlines(10) starts from the beginning of the file and reads lines until
# 10 characters are covered. The second readlines(10) continues from where the first left off.
# print(f.readlines(100))  # e) as many whole lines as it takes to pass 100 characters
# print(f.readlines(-1))   # e) everything that's left (same as no argument)



# a) first 50 characters
first_50 = f.read(50)

# b) next four lines, collected into a list instead of printed
next_four = []
for i in range(1, 5):
    next_four.append(f.readline())

# c) next ~100 characters, rounded up to complete lines
next_100 = f.readlines(100)

f.close()

print(f"First 50 characters: {first_50}")
print(f"Next four lines, as list by line: {next_four}")
print(f"Next 100 characters, as list by line, rounded up to complete lines: {next_100}")