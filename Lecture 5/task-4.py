phrase = input("Enter a phrase: ")
space_counter = 0
for char in phrase:
    if char in " ":
        space_counter += 1
print("Number of spaces: ",space_counter)