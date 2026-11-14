num_chocolates = int(input("Number of chocolates: "))
num_people = int(input("Number of people: "))

share_of_each_person = num_chocolates // num_people
remainder = num_chocolates % num_people

print(f"Each person shares: {share_of_each_person}")
print(f"Remainder of chocolates: {remainder}")