# ---------------------------------------
# Lab 1: File Handling
# ---------------------------------------

with open("about_me.txt") as file:
    pass # used as a placeholder, haven't written anything

with open("about_me.txt", "a") as file: # "a" (append) mode is used instead of "w" (write) to protect existing content
    file.write("\nIf you could do anything for your perfect night out, where would you go and what would you do?\n\n")
    file.write("My perfect night out would be a drive at the beach and just having random conversations with my friends.")