code a program for online dictionary:
username
password
registration
removal of username


user=[]
user=input("Enter your username")
psw=int(input("Enter your password"))

if user=="lala" and psw==123: 
    print("Welcome to online books dictionary")
    cat=int(input("\n1: for Physics ,\n2: for Chemistry, \n3: for Biology:\n"))   
    if cat==1:
        print("Welcome to Physics Books, press 1 for books list")
    elif cat==2:
        print("Welcome to Chemistry Books, press 2 for books list ")
    elif cat==3:
        print("Welcome to Biology Books, press 3 for books list")
elif user=="lala":
    print("Your passwor is wrong")
elif psw==123:
    print("Your username is wrong")
else:
    print("invalid Id or username")
list1=["a", "b", "c", "d"]
list2=["e", "f", "g" , "h"]
list3=["i", "j", "k", "l"]

print(list1)

