day_number = int(input("Enter day number: "))
day_name = None
match day_number:
    case 1: 
        day_name = "Monday"
    case 2: 
        day_name = "Tuesday"
    case 3: 
        day_name = "Wednesday"
    case 4: 
        day_name = "Thursday"
    case 5: 
        day_name = "Friday"
    case 6: 
        day_name = "Saturday"
    case 7: 
        day_name = "Sunday"
    case _:
        print("Invalid month number")
print("Day Name:", day_name)
    