phrase = input("Enter a phrase: ")
count = 0
digits = "1234567890"
for char in phrase:
    if char in digits:
        count += 1
print(f"Digit count {count}")