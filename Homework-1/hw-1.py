price = int(input("Price of one pack: "))
for packs in range(1,6):
    cost = packs * price
    print(f"{packs} x {price} = {cost}")