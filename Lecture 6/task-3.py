
safe = True
n = int(input("N: "))
step = int(input("Step: "))
total = 0
if step < 0:
    print("Step cannot be negative")
    safe = False
if n < 1:
    print("N cannot be less than 1")
    safe = False
if safe:
    for num in range(1,n+1,step):
        total += num

    print(f"Total: {total}")



