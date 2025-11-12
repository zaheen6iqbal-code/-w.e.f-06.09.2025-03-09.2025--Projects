'''Weekend Assignment (5th sept 2025) 

- 2 Programs, Must have 
- Nested Loops
- Nested Decisions
- multiple Operators
- Smart logics

#Program that can work like a flow of Online Driving License, Sindh!

1:Login (CNIC Number, Password)
2:Category (Learning, Permananet, Renew)rp=input("cash receipt (y/n):").lower()
3:Payment Account (Bank, Jazz-Cash, Easy-Paisa)
4:Challan Receipt (Yes/No)
5:Submitted Form Download (Dispatch/Download)'''


while True:
    print("\n--- MAIN MENU ---")
    CNIC=input("Enter your CNIC Number to login:")
    
    while CNIC=="42501-1234567-8":
        print("Welcome to online DSL!")
        cat=int(input("select your Category of License :\n1: Learner's :\n2: Permanent :\n3: Renewal:"))
        if cat==1: 
            print("\n1: Welcome to Learner's License, Submit required documents & generate challan:")  
        
        elif cat==2:
            print("\n2: Welcome to Permanent License, Submit required documents & generate challan:")
        
        elif cat==3:
            print("\n3: Welcome to Renewal License, Submit required documents & generate challan:")
            ch=int(input("select your Type of challan, \n1: 500 (Learner's) : \n2: 2000 (Permanent) : \n3: 1000 (Renewal):"))
            if ch==1:
                print("Received payment of Learner's license challan :")
            elif ch==2:
                print("Received payment of Permananent's license challan :")
            elif ch==3:
                print("Received payment of Renewel's license challan :")
                tp=int(input("select your Type of payment, \n1: Bank : \n2: Jazz-Cash : \n3: Easy-Paisa:"))
                if tp==1:
                    print("Welcome to Bank: \n enter your account number:")
                elif tp==2:
                    print("Welcome to Jazz-Cash: \n enter your account number:")
                elif tp==3:
                    print("Welcome to Easy-Paisa: \n enter your account number:")
                    pr=int(input("Payment Received! Thank you:"))
                if pr==y:
                    print("Receipt generated")
                elif pr==n:
                    print("Do You want to Download or Submitted Form")
                    sf=int(input("Select Type of Form, \n1: Dispatch :/2: Download"))
                    if sf==1:
                        print("Submitted Form is dipatched, Thank You for using DLS")
                    elif sf==2:
                        print("Submitted Form is dowloaded, Thank You for using DLS")
