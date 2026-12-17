while True:
    print("1.For Addition")
    print("2.For Subtraction")
    print("3.For Multiple")
    print("4.For Division")
    print("5.For remainder")
    print("6.For power")

    ch=int(input("1,2,3,4,5,6,7"))
    if ch==1:
      x=int(input("Enter first number:"))
      y=int(input("Enter Second number:"))
      print(x, "-", y, "=", x - y)


      def sum(x, y):
          return (x + y)


      print(sum(x, y))

    elif ch==2:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "-", y, "=", x - y)


        def sub(x, y):
            return (x - y)


        print(sub(x, y))


    elif ch==3:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "*", y, "=", x * y)


        def mul(x, y):
            return (x * y)


        print(mul(x, y))


    elif ch==4:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "/", y, "=", x / y)


        def divi(x, y):
            return (x / y)


        print(divi(x, y))


    elif ch==5:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "%", y, "=", x % y)

        def remender(x, y):
            return (x % y)


        print(remender(x, y))

    elif ch==6:
        x = int(input("Enter first number:"))
        y = int(input("Enter Second number:"))
        print(x, "**", y, "=", x ** y)

        def power(x, y):
            return (x ** y)


        print(power(x, y))

    elif ch==7:
      print("incorect number")
    continue #break is use for stop a LOOP'''










