word = input("Enter a word: ")
letter_repeated = input("Choose a letter you want to find in the word given: ")
counter = 0
for char in word:
    if char == letter_repeated:
        counter += 1
print("Letter has been repeated", counter,"times.")
