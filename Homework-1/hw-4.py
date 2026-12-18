sent = input("Enter a sentence: ")
cleaned = ""
spaces = 0
for char in sent:
    if char == ".":
        break
    elif char == " ":
        spaces += 1
    else: 
        cleaned = cleaned + char
print("Cleaned: ",cleaned)
print("Spaces removed: ", spaces)