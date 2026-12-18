tickets = int(input("Number of tickets: "))
step = int(input("Winner every: "))
if tickets < 1:
    print("Invalid number of tickets")
elif step < 1:
    print("Invalid step")
else: 
    total = 0
    for tickets in range(1, tickets+1, step):
        print("Winning ticket: ",tickets)
        total = total + tickets
        if total > 50:
            print("Prize fund full")
            break
        print("Total: ",total)