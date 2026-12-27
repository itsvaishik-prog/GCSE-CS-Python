target = int(input("Enter the Target Savings: "))
total = 0
days = 1
while total < target:
    savings = int(input(f"Day-{days} Savings: "))
    total = total + savings
    if total >= target:
        print(f"Total Savings: {total}")
        print("You have reached the Target in",days, "days")
        break
    days += 1
    
