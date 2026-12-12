word_1 = input("Enter the first word: ")
word_2 = input("Enter the second word: ")
if len(word_2) != len(word_1):
    print("mismatched length try again")
else: 
    for c1,c2 in zip(word_1,word_2):
        if c1 == c2:
            print(c2)