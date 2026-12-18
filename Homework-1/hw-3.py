secret = input("Secret word: ")
guess = input("Guess: ")
if len(secret) != len(guess):
    print("Lengths do not match")
else:
    count = 0
    for i in range(len(secret)):
        if secret[i] == guess[i]:
            print("Match: ",guess[i])
            count += 1
    print("Letters in the correct place: ",count)