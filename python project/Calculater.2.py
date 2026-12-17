from random import choice

while True:
    print("1.For Addition")
    print("2.For Subtraction")
    print("3.For Multiple")
    print("4.For Division")
    print("5.For remainder")
    print("6.For power")

    ch=int(input("1,2,3,4,5,6"))
    if ch==1:
      x=int(input("Enter first number:"))
      y=int(input("Enter Second number:"))
      print(x,"+",y,"=",x+y)

    elif ch==2:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "-", y, "=", x - y)

    elif ch==3:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "*", y, "=", x * y)

    elif ch==4:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "/", y, "=", x / y)

    elif ch==5:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "%", y, "=", x % y)

    elif ch==6:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "**", y, "=", x ** y)

    elif ch==7:
      print("incorect number")
    break #break is use for stop a LOOP'''

"""x=1
while x<=10:
    if x==5:
        break#break is use for stop a LOOP
    print(x)
    x = x + 1"""

'''a=1
while a<=10:
    if a==5:
        continue#continue is use for JUMP from a specific value
    print(a)
    a = a + 1'''

while True:
    x=int(input("Enter"))
    c=x**2
    print(c)
    if x**2==-1*c:
        print("imagen number")

    else:
        print("Real number")



