word = input("Enter a word: ")
digit_counter  = 0
for char in word:
    if char in "1234567890":
        digit_counter += 1
print("Digit count:", digit_counter)