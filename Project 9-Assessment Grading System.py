'''Assessment Grading System (Abdul Sami)
List
Nested if 
Nested loop if application / loop
Decisions'''

while True:
    print("Welcome to Assessment Grading System")
    er=int(input("Enter your enrollment number to login in system")) #er=enrollment number

if er==1234:
    print("you have succefully login to System") 
    cat=int(input("\n Press 1: Grading, \n press 2: for Assessment:"))
    if cat==1:
        print=int(input("Welcome To Grading, /n Enter Your age"))  
    elif cat==2:
        print=int(input("Welcome To kids Assessment, /n Enter Your age"))  
        if age>=30:
           print("Eligible")
        else:
           print("Not Eligible")

    else:
        print("Try Again")

list=[1,2,3,4]
     