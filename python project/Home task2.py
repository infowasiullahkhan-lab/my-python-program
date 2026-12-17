while True:
    print("1.For Addition")
    print("2.For Subtraction")
    print("3.For Multiple")
    print("4.For Division")

    ch=int(input("1,2,3,4"))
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

def sum(x,y):
    return (x+y)
print(sum(x,y))

def sub(x,y):
    return (x-y)
print(sub(x,y))

def mul(x,y):
    return (x*y)
print(sum(x,y))

def divi(x,y):
    return (x/y)
print((x,y))