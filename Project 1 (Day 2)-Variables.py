'''#Project 1

#Variables in python!
#1
name="Zahid"
print("name",name)


#2
a="Emaan"
b="Fatima"
print(a+b)


#3
#a***3 + b***3 = (a + b)*(a**2 - a*b + b**2)

a=10
b=15
quad=(a + b)*(a**2 - a*b + b**2)
print (quad)


#4
#(a+b+c)**2 = (a**2 + b**2 + c**2 + 2*a*b + 2*b*c + 2*c*a)

a=22
b=33
c=44
quad= (a**2 + b**2 + c**2 + 2*a*b + 2*b*c + 2*c*a)
print (quad)


#5
#v=u+a*t

v=80
u=35
a=50
t=24
v= (u+a*t)
print (v)


#6
pi=3.142
r=20

areaofcircle = (pi * r**2) 
print (areaofcircle)


#7
num1=25
num2=50

add=num1+num2
sub=num1-num2
div=num1/num2
mul=num1*num2
print("This is Addition:",add,"\nThis is Subtraction:",sub,"\nThis is Division:",div,"\nThis is Multiplication:",mul)


#8
Suleiman=8
Usman=6

check=Suleiman!=Usman
print(check)


#9
obtain=int(input("Enter your obtained marks:(max:1100 above is danger:)"))
total=1100
per=(obtain/total)*100

if per>=85:
    print("A+, and Percentage is:",per)
elif per>=75:
    print("A, and Percentage is:",per)
elif per>=65:
    print("B, and Percentage is:",per)
elif per>=55:
    print("C, and Percentage is:",per)
else:
    print("Fail",per)


#10
Code a python program, which receives a value from user,
and decides what user want to calculate?'''

user=int(input("Press 1 for Addition \n "Press 2 for Substraction \n "Press 3 for Division" \n "Press 4 for Multiplication"))
print ("simple calculator")

Add=int(input("Press 1 for Addition:"))
Sub=int(input("Press 2 for Substraction"))
Div=int(input("Press 3 for Division"))
Mul=int(input("Press 4 for Multiplication"))

if add==1:
    print(int(input("Value of Number 1")))
elif sub==2:
    print(int(input("Value of Number 2")))
elif div==3:
    print(int(input("Value of Number 3")))
else mul==4:
    print(int(input("Value of Number 4")))
