phrase = input("Enter phrase: ")
character = input("Enter character: ")
count = 0
for char in phrase:
    if char.lower() == character.lower():
        count += 1
print("Count: ", count)