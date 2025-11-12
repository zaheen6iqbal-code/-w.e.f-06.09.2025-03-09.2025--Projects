'''code a restaurant management system:
1. cuisine selection (Desi, chinese, seafood)
2. further menu card selection and rates calculation
3. food served
4. billing
5. paid
6. feedback

must have nested decisions, while, for'''

while True:
    print("\nWelcome to Sindh Cafe:")
    mm=input(f"Welcome to Main Menu, \n1: for Available Cuisines")
    
    if mm==1:
        print=int(input("\nAvailable Cuisines:"))
        cs=(f"Welcome to cuisine selection:\n1: for Desi :\n2: for chinese :n\3 for seafood:")
    
        if cs==1:
            print=int(input("Welcome to Desi cuisines, \n1: Mutton Karahi :\n2: Beef Boti :\n3: Chichen Handi : \n4: Beef Biryani:"))
        elif cs==2:
            print=int(input("Welcome to chines cuisines, \n1: Chicken Vegetable Rice :\n2: Sushi : \n3: Chicken Macroni : \n4: chicken Manchurian:"))
        elif cs==3:
            print=int(input("Welcome to seafood cuisines, \n1: Fried Prawns :\n2: Grilled Fish : \n3: Fish Fingers : \n4: prawn curry:"))
            inp=int(input("\n1: for further menu card, \n2: for rates calculation:"))
            if inp==1:
                print("Welcome to further menu card!")
            elif inp==2:
                print("Welcome to rates calculation!")
                mu=int(input("Rates , \n1: 5000 : \n2: 10000 : n\3: 15000 : n\4: 20000:"))
                if amu==1 or amu==2 or amu==3 or amu==4:
                    print("Transaction succefully done! thank you for using our ATM services")
                    rp=input("cash receipt (y/n):").lower()
                elif rp=="y":
                    print("Receipt generated")
                else:
                    print("Wrong input")

