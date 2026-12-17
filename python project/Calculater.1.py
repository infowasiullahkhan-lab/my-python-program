# """a=int (input("enter:"))
# if a>=60:
#     print("Pass")

# else:
#     print("failed")

# x=int (input("enter:"))
# y=int (input("enter:"))
# if x*y!=0:
#     print("natural number")

# else:
#     print("whole number")"""



ch=input("Operater")
a=int(input("Enter first number"))
b=int(input("Enter first number"))
if ch=="+":
    print("Addition of to number is",a+b)

elif ch=="-":
    print("subtration of to number is",a-b)

elif ch=="*":
    print("Multiplcation of to number is",a*b)

elif ch=="/":
    print("Division of to number is",a/b)

elif ch=="**":
    print("Power of to number is",a**b)

elif ch=="//":
    print("Float of to number is",a//b)

else:
     print("Incorrect Operator")
# while True: print(eval(input("Everthing calculate<<<")))