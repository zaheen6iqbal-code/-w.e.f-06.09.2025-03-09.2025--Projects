'''code a python program,in which Program asks from user for atleast 3 features like
1: age
2: gender

> --- if age is below 18 move it towards kids or adult category

the program further leads you to the clothing categories/ Types:

1:casual
2:formal

the program further leads you towards the selection of
1:colors categories like (cool, dark, light)


Program must  have, Decisions,Nested if, multiple operators, relational/comparison oprs'''

age=int(input("Enter Your age"))

if age>18:
    print ("Eligible")
    if age>=18:
        print("Welcome to Chase Up")
        gender=int(input("Press 1: for kids, \n press 2: for adulsts, \n press 3: for senior citizens"))
    elif gender>=18:
        print=int(input("Welcome To kids category, /n Enter Your age"))
        cat=int(input("Press 1: cool, \n press 2: for dark, \n press 3: for light"))  
    elif age>=30:
        print=int(input("Welcome To adults category, /n Enter Your age"))
        if age>=30:
           print("Eligible")
        else:
           print("Not Eligible")

    elif age>=60:
           age=int(input("Welcome To senior citizen category, /n Enter Your age"))
           if per<=60:
              print ("Eligible")
           else:
              print ("Not Eligible")
else:
    print ("Not Eligible")