
MENU = """====================================
       MOVIE TICKET BOOKING
====================================

1. View Movies
2. Book Tickets
3. Check Booking Summary
4. Cancel Booking
5. Exit

====================================
Enter your choice:"""

AVAILABLE = """Available Movies:

1. Pushpa 2     - ₹200
2. Kalki 2898 AD - ₹180
3. Devara       - ₹150"""

SELECT = """Select a Movie:
1. Pushpa 2
2. Kalki 2898 AD
3. Devara"""

PUSHPA_2 = 1
KALKI_2898_AD = 2
DEVARA = 3

PUSHPA_2_TP= 200
KALKI_2898_AD_TP = 180
DEVARA_TP = 150

seats = 50
while True:
    print(MENU)
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
           print(AVAILABLE) 
        case 2:
            print(SELECT)
            movie_select = int(input("Enter Movie Choice: "))
            number_of_tickets =  int(input("Enter number of tickets: "))
            if number_of_tickets <= 0 or number_of_tickets > 50:
                print("ERROR")
            else:
                print("Booking Sucessful!")
                seats = seats - number_of_tickets
                amount = 0 # this is for movie choice
                if movie_select == PUSHPA_2:
                    amount = amount + PUSHPA_2_TP
                elif movie_select == KALKI_2898_AD:
                    amount = amount + KALKI_2898_AD_TP
                elif movie_select == DEVARA:
                    amount = amount + DEVARA_TP
                else:
                    print("Invalid selection")
            
            
