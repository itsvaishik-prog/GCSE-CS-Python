phrase = input("Enter a phrase: ")
for i, char in enumerate(phrase):
    if i % 2 == 1:
        print(f"{i}-{char}")