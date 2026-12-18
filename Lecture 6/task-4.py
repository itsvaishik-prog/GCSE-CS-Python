text = input("Enter a text: ")
for char in text:
    if char in "aeiouAEIOU":
        continue
    print(char)