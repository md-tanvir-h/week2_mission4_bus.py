print("\n\n", "*" * 10, "Welcome to Tanvir Bus Ticket Counter", "*" * 10, "\n")

total_seats = 40
seat = []
booked_seat = [f"UB"] * total_seats     #initially all seats are not booked

for i in range(total_seats):
    if 0 <= i <= 9:
        seat.append(f"A0{i}")
    elif 10 <= i <= 19:
        seat.append(f"B{i}")
    elif 20 <= i <= 29:
        seat.append(f"C{i}")
    elif 30 <= i <= 39:
        seat.append(f"D{i}")


booked_indices = [5, 6, 9, 12, 13, 15, 16, 17, 19, 20, 25, 26, 31, 33, 39]

for idx in booked_indices:
    booked_seat[idx] = "B"

count_av_seats  = 0
per_re_seat_price = 800.00
stu_s_price = 800 - 800 * 0.20
child_s_price = 800 - 800 * 0.50
Total_Revenue = 0


while True:
    print("Choose your option from the menu screen: ")
    print(f"    {'1) Book ticket':<30}{'2) Available Seat':<30}")
    print(f"    {'3) Daily Sales Summery' :<30}{'4) Close Counter':<30}\n")

    opt_1 = input("Enter your option no: ")

    if opt_1 in ("1", "i"):
        print("\nSelect your destination route from the given choice below: \n")
        print(f"    {'1) Dhaka --> Chattogram':<30}{'2) Dhaka --> Sylhet':<30}")
        print(f"    {'3) Dhaka --> Rajshahi':<30}{'4) Dhaka --> Rangpur':<30}\n")

        opt_2 = input("Enter your option no: ")

        if opt_2 in ("1", "i"):
            opt_3 = int(input("How many ticket you want to buy? - "))

            for i in range(total_seats):
                if booked_seat[i] == "UB":
                    count_av_seats = count_av_seats + 1

            if opt_3 <= count_av_seats:
                print("\nYou can select your seats willingly, Choose your seats : \n")
                print(f"    {'1) Show all seats':<30}{'2) Show unbooked seats':<30}")
                print(f"    {'3) Show booked seats':<30}\n")

                opt_6 = input("Enter your option no: ")

                if opt_6 == "1":
                    print("_" * 110)
                    print("\n")
                    for i in range(len(seat)):
                        seat_info = f"{seat[i]}({booked_seat[i]})"
                        print(f"|{seat_info:^9}|", end="")
                        
                        if (i + 1) % 10 == 0:
                            print("\n")
                            
                    print("_" * 110)
                    print(f"* UB -> Unbooked | B -> Booked | {count_av_seats} seats available.\n")
                    count_av_seats = 0

                elif opt_6 == "2":
                    print("_" * 110)
                    print("\n")
                    for i in range(len(seat)):
                        if booked_seat[i] == "UB":
                            seat_info = f"{seat[i]}({booked_seat[i]})"
                            print(f"|{seat_info:^9}|", end="")
                            
                        if (i + 1) % 10 == 0:
                            print("\n")
                            
                    print("_" * 110)
                    print(f"* UB -> Unbooked | B -> Booked | {count_av_seats} seats available.\n")
                    count_av_seats = 0

                elif opt_6 == "3":
                    print("_" * 110)
                    print("\n")
                    for i in range(len(seat)):
                        if booked_seat[i] == "B":
                            seat_info = f"{seat[i]}({booked_seat[i]})"
                            print(f"|{seat_info:^9}|", end="")
                            
                        if (i + 1) % 10 == 0:
                            print("\n")
                    
                            
                    print("_" * 110)
                    print(f"* UB -> Unbooked | B -> Booked | {count_av_seats} seats available.\n")
                    count_av_seats = 0



                print("Sir/Maam,Please enter required info of yours - \n")
                Cust_name = input("Name : ")
                Cust_phone = int(input("Phone no : "))
                Nid_no = int(input("NID No : "))

                print("")

                opt_4 = int(
                    input(
                        f"No of children (50% OFF) - "
                    )
                )
                print("")
                opt_5 = int(
                    input(
                        f"No of students (20% OFF) - "
                    )
                )
                print("")

                g_no = opt_3 - opt_4 - opt_5
                ch_no = opt_4
                stu_no = opt_5

                general_total_ticket_price = 0
                total_ticket_p_child = 0
                total_ticket_p_student = 0

                if g_no > 0:
                    general_total_ticket_price = g_no * per_re_seat_price
                if opt_4 > 0:
                    total_ticket_p_child = ch_no * child_s_price
                if opt_5 > 0:
                    total_ticket_p_student = stu_no * stu_s_price

                Total_amount = (
                    general_total_ticket_price + total_ticket_p_child + total_ticket_p_student
                )

                
                confirm_seats = list(map(int, input("Enter seat no that you want to book (space separated): ").split()))
                booked_names = ", ".join([seat[i] for i in confirm_seats])

                if opt_3 >= 5:
                    Total_amount = Total_amount - 100

                    opt_6 = input("Do you want to see the total amount? - ")

                    print(f"\nYour total amount stands : ৳ {Total_amount}\n")
                    if opt_6 in ("YES", "Yes", "y"):
                        receipt = f"""
                        {'=' * 50}
                        {'Tanvir Bus Station':^50}
                        {'=' * 50}
                        Name         : {Cust_name}
                        Phone No     : {Cust_phone}
                        NID No       : {Nid_no}
                        Bus No       : Dhaka Metro Kha 156 8965
                        Booked Seats : {booked_names}
                        {'-' * 50}
                        {'Amount Breakdown':^50}
                        {'-' * 50}
                        {f'General Seat  x {g_no}':<25} ৳ {general_total_ticket_price:>11.2f}
                        {f'Children Seat x {ch_no}':<25} ৳ {total_ticket_p_child:>11.2f}
                        {f'Student Seat  x {stu_no}':<25} ৳ {total_ticket_p_student:>11.2f}
                        {'-' * 50}
                        {'Total Price (-100)':<25} ৳ {Total_amount:>11.2f}
                        {'='* 50}
                        *100 tk deducted for 5 or more tickets bought at once.
                        """
                    confirm_book = input(f"Are you confirming to buy {opt_3} tickets? (y/n) - ")
                    if confirm_book in ("yes","YES","y"):
                        for idx in confirm_seats:
                            booked_seat[idx] = "B"
                        Total_Revenue = Total_Revenue + Total_amount

                    print(receipt)
                    print("")
                    count_av_seats = 0

                else:
                    opt_6 = input("Do you want to see the total amount? - ")
                    print(f"\nYour total amount stands : ৳ {Total_amount}\n")
                    if opt_6 in ("YES", "Yes", "y"):
                        receipt = f"""
                        {'=' * 50}
                        {'Tanvir Bus Station':^50}
                        {'=' * 50}
                        Name     : {Cust_name}
                        Phone No : {Cust_phone}
                        NID No   : {Nid_no}
                        Bus No       : Dhaka Metro Kha 156 8965
                        Booked Seats : {booked_names}
                        {'-' * 50}
                        {'Amount Breakdown':^50}
                        {'-' * 50}
                        {f'General Seat  x {g_no}':<25}   ৳ {general_total_ticket_price:>11.2f}
                        {f'Children Seat x {ch_no}':<25}   ৳ {total_ticket_p_child:>11.2f}
                        {f'Student Seat  x {stu_no}':<25}   ৳ {total_ticket_p_student:>11.2f}
                        {'-' * 50}
                        {'Total Price':<25}   ৳ {Total_amount:>11.2f}
                        {'='* 50}"""

                    confirm_book = input(f"Are you confirming to buy {opt_3} tickets? (y/n) - ")
                    if confirm_book in ("yes","YES","y"):
                        for idx in confirm_seats:
                            booked_seat[idx] = "B"
                        Total_Revenue = Total_Revenue + Total_amount

                    print(receipt)
                    print("")
                    count_av_seats = 0
            else:
                print(f"\nSorry Sir, {opt_3} seats are not available.")
                print(f"Current available seats number for 'Dhaka -> Ctg' are : {count_av_seats}")
                count_av_seats = 0

                x = input("\nDo you want to book? (y/n) - ")
                if x in ("No","no","n"):
                    print("\nThank you very much, Sir/Maam for coming to our bus station.\n")
                    exit()
        elif opt_2 in ("2", "3","4"):
            print("\nThis route is now not availabe for trip, Its under construction.\n")
        else:
            print("\nInvalid option chosed.\n")



    elif opt_1 in ("2", "ii"):
            print("\nSelect your destination route from the given choice below: \n")
            print(f"    {'1) Dhaka --> Chattogram':<30}{'2) Dhaka --> Sylhet':<30}")
            print(f"    {'3) Dhaka --> Rajshahi':<30}{'4) Dhaka --> Rangpur':<30}\n")

            opt_2 = input("Enter your option no: ")

            if opt_2 in ("1", "i"):
                opt_3 = int(input("\nHow many ticket you want to buy? - "))

                for i in range(total_seats):
                    if booked_seat[i] == "UB":
                        count_av_seats = count_av_seats + 1

                if opt_3 <= count_av_seats:
                    print("\nYou can select your seats willingly, Choose your seats : \n")
                    print(f"    {'1) Show all seats':<30}{'2) Show unbooked seats':<30}")
                    print(f"    {'3) Show booked seats':<30}\n")

                    opt_6 = input("Enter your option no: ")

                    if opt_6 == "1":
                        print("_" * 110)
                        print("\n")
                        for i in range(len(seat)):
                            seat_info = f"{seat[i]}({booked_seat[i]})"
                            print(f"|{seat_info:^9}|", end="")
                            
                            if (i + 1) % 10 == 0:
                                print("\n")
                                
                        print("_" * 110)
                        print(f"* UB -> Unbooked | B -> Booked | {count_av_seats} seats available.")
                        count_av_seats = 0

                    elif opt_6 == "2":
                        print("_" * 110)
                        print("\n")
                        for i in range(len(seat)):
                            if booked_seat[i] == "UB":
                                seat_info = f"{seat[i]}({booked_seat[i]})"
                                print(f"|{seat_info:^9}|", end="")
                                
                            if (i + 1) % 10 == 0:
                                print("\n")
                                
                        print("_" * 110)
                        print(f"* UB -> Unbooked | B -> Booked | {count_av_seats} seats available.")
                        count_av_seats = 0

                    elif opt_6 == "3":
                        print("_" * 110)
                        print("\n")
                        for i in range(len(seat)):
                            if booked_seat[i] == "B":
                                seat_info = f"{seat[i]}({booked_seat[i]})"
                                print(f"|{seat_info:^9}|", end="")
                                
                            if (i + 1) % 10 == 0:
                                print("\n")
                        
                                
                        print("_" * 110)
                        print(f"* UB -> Unbooked | B -> Booked | {count_av_seats} seats available.")
                        count_av_seats = 0

    elif opt_1 in ("3", "iii"):
        print("\nTodays total revenue : " , Total_Revenue)
        print("")

    elif opt_1 in ("4", "iv"):
        close = input("\nDo you want to close the counter? (y/n) - ")
        if close == "y":
            print("\nThank You Very Much for today's Journey.\n")
            exit()



                


