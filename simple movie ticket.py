login_id = 123
password = 456
user_id = int(input("Enter your Login ID: "))
user_password = int(input("Enter your Password: "))
if user_id == login_id and user_password == password:
    print("Login Successful")
    print("\n1. Change Login ID")
    print("2. Change Password")
    print("3. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        login_id = int(input("Enter new Login ID: "))
        print("Login ID changed successfully")
    elif choice == 2:
        password = int(input("Enter new Password: "))
        print("Password changed successfully")
    else:
        print("Thank you")
    s1 = 150
    s2 = 150
    s3 = 150
    s4 = 150
    s5 = 150
    s6 = 150
    s7 = 150
    s8 = 150
    s9 = 150
    s10 = 150
    var = True
    payment_success = False
    while(var):
        choice = int(input("Tamil-1, English-2: "))
        match choice:
            case 1:
                tam_movie = {1: "RRR", 2: "LEO", 3: "JOE", 4:"PADAYAPPA", 5: "LYK", 6: "availiable_seats"}
                for key, value in tam_movie.items():
                    print(f"{value} - {key}")  
                tamil_movie = int(input("Choose which movie want to book (or) check availability for press 6:"))
                if tamil_movie != 6: 
                        book_seats = int(input("Enter how many seats want to book: "))
                        if book_seats < 0:
                            book_seats = -(book_seats)
                            print(book_seats)
                        payment = int(input("Choose Payment Method [Press 1 for GPay / Press 2 for PhonePe] : "))
                        if payment == 1:
                            pricee = 120
                            pricee = pricee*book_seats
                            print("The price of ",book_seats, "ticket price is", pricee)
                            proceed = int(input("Are you proceed for complete Payment: YES-1 / NO-2: "))
                            if proceed == 1:
                                print("Payment successful")
                                payment_success = True
                            elif proceed == 2:
                                print("You are showing not interest for proceeded to complete payment!")
                                payment_success = False
                        elif payment == 2:
                            pricee = 125
                            pricee = pricee*book_seats
                            print("The price of ",book_seats, "ticket price is", pricee)    
                            proceed = int(input("Are you proceed for complete Payment: YES-1 / NO-2: "))
                            if proceed == 1:
                                print("Payment successful")
                                payment_success = True
                            elif proceed == 2:
                                print("You are showing not interest for proceeded to complete payment!")
                                payment_success = False
                        else:
                            print("Invaild payment option")
                            payment_success = False
                       
                        if payment_success:              
                            print("Booking Successful")
                        else:
                            print("Booking Failed due to payment issue")
                    #else:
                        #print("Invaild option")
                else:
                    avail_seats = int(input("choose which moive seats want to check availability: "))
                    pro = {1: "YES", 2: "NO"}
                    for key, value in pro.items():
                        print(f"{value} - {key}")
                match tamil_movie:
                    case 1:
                        s1 = s1 - book_seats
                        if proceed == 1:
                            print("Your are booked",book_seats, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")
                    case 2:
                        s2 = s2 - book_seats
                        if proceed == 1:
                            print("Your are booked",book_seats, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")
                    case 3:
                        s3 = s2 - book_seats
                        if proceed == 1:
                            print("Your are booked",book_seats, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")
                    case 4:
                        s4 = s4 - book_seats
                        if proceed == 1:
                            print("Your are booked",book_seats, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")
                    case 5:
                        s5 = s5 - book_seats
                        if proceed == 1:
                            print("Your are booked",book_seats, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")
                    case 6:
                        tami_movie = {1: "RRR", 2: "LEO", 3: "JOE", 4:"I", 5: "LYK"}
                        for key, value in tami_movie.items():
                            print(f"{value} - {key}")
                        if avail_seats == 1:
                            print(s1)
                        elif avail_seats == 2:
                            print(s2)
                        elif avail_seats == 3:
                            print(s3)
                        elif avail_seats == 4:
                            print(s4)
                        elif avail_seats == 5:
                            print(s5)
                        else:
                            print("invalid movie choice")
                    case 7:
                        var = False    
                    case _:
                        print("invalid movie choice")
            case 2:
                eng_movie = {1: "Jaws", 2: "Dune", 3: "Heat", 4: "Reds", 5: "Babe", 6: "available_seats"}
                for key, value in eng_movie.items():
                    print(f"{value} - {key}")
                english_movie = int(input("Choose which movie want to book (or) check availability for press 6:"))
                if english_movie != 6:
                    book_seat = int(input("Enter how many seats want to book: "))
                    if book_seat < 0:
                            book_seat = -(book_seat)
                            print(book_seat)
                    pay = int(input("Choose Payment Method [Press 1 for GPay / Press 2 for PhonePe] : "))
                    if pay == 1:
                        price = 120
                        price = price*book_seat
                        print("The price of ",book_seat, "ticket price is", price)
                        proceed = int(input("Are you proceed for complete Payment: YES-1 / NO-2: "))
                        if proceed == 1:
                            print("Payment successful")
                            payment_success = True
                        elif proceed == 2:
                            print("You are showing not interest for proceeded to complete payment!")
                            payment_success = False
                    elif pay == 2:
                        price = 125
                        price = price*book_seat
                        print("The price of ",book_seat, "ticket price is", price)
                        proceed = int(input("Are you proceed for complete Payment: YES-1 / NO-2: "))
                        if proceed == 1:
                            print("Payment successful")
                            payment_success = True
                        elif proceed == 2:
                            print("You are showing not interest for proceeded to complete payment!")
                            payment_success = False
                    else:
                        print("Invaild payment option")
                        payment_success = False

                    if payment_success:
                        print("Booking Successful")
                    else:
                        print("Booking Failed due to payment issue")
                else:
                    avail_seat = int(input("choose which moive seats want to check availability: "))
                    pro = {1: "YES", 2: "NO"}
                    for key, value in pro.items():
                        print(f"{value} - {key}")
                match english_movie:
                    case 1:
                        s6 = s6 - book_seat
                        if proceed == 1:
                            print("Your are booked",book_seat, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")
                    case 2:
                        s7 = s7 - book_seat
                        if proceed == 1:
                            print("Your are booked",book_seat, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")   
                    case 3:
                        s8 = s8 - book_seat
                        if proceed == 1:
                            print("Your are booked",book_seat, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")
                    case 4:
                        s9 = s9 - book_seat
                        if proceed == 1:
                            print("Your are booked",book_seat, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")
                    case 5:
                        s10 = s10 - book_seat
                        if proceed == 1:
                            print("Your are booked",book_seat, "seats")
                        elif proceed == 2:
                            print("Due to payment not completed Booking Failed!")
                        else:
                            print("invalid option")
                    case 6:
                        engli_movie = {1: "Jaws", 2: "Dune", 3: "Heat", 4: "Reds", 5: "Babe"}
                        for key, value in engli_movie.items():
                            print(f"{value} - {key}")
                        if avail_seat == 1:
                            print(s6)
                        elif avail_seat == 2:
                            print(s7)
                        elif avail_seat == 3:
                            print(s8)
                        elif avail_seat == 4:
                            print(s9)
                        elif avail_seat == 5:
                            print(s10)
                        else:
                            print("invalid movie choice")
                    case 7:
                        var = False    
                    case _:
                        print("invalid choice")
            case _:
                print("Invaild choice")
else:
    print("Invalid Login ID or Password")
