while True:
    print("Welcome To UMS Main Menu")
    print("1. Add Student")
    print("2. Add Course")
    print("3. Enroll Student In a Role")
    print("4. Assign Teacher To a Role")
    print("5. View Students")
    print("6. View Teachers")
    print("7. Exit")

    choice=input("Enter Your Choice")
    
    if choice == "1":
        print("\n--- Enrollment MENU ---")
        print("1. name")
        print("2. Enrollment No.")
        print("3. Department")
        print("4. Return to Main Menu")

    elif choice == "2":
        print("\n--- Course MENU ---")
        print("1. name")
        print("2. Enrollment No.")
        print("3. Department")
        print("4. Return to Main Menu")
        mt=int(input("\n1: Enrollment Section, \n2: Course Menu"))
        if mt==1:
            print("Welcome to Enrollment Section, Enter your E.N")
        elif mt==2:
            print("Welcome to Course Menu, Select Your Course")
            es=int(input("Add Students Bio-data"))
    
    else:
        print("Invalid choice, try again")        

    