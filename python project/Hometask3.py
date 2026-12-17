"""while True:
 def information():
    global name, ID, urdu, Eng, Maths, comp, obt,per
    name = input("Enter your name:")
    ID = int(input("Enter your ID:"))
    urdu = int(input("enter your urdu marks:"))
    Eng = int(input("enter your English marks:"))
    Maths = int(input("enter your Maths marks:"))
    comp = int(input("enter your computer marks:"))
 def result():
    print("Name:",name)
    print("ID:", ID)

    obt=urdu+Eng+Maths+comp
    if obt<=400:
        print(obt)
    else:
        print("Irrentranavent Number")
    per=obt/400*100
    print("Percentage:",per)

 print(information())
 print(result())"""


while True:
 def information():
    global name, ID, urdu, Eng, Maths, comp, obt,per
    name = input("Enter your name:")
    ID = int(input("Enter your ID:"))

    urdu = int(input("enter your urdu marks:"))
    if urdu<=100:
        print(urdu)
    else:
     Eng = int(input("enter your English marks:"))
    if Eng<=100:
        print(Eng)
    else:
     Maths = int(input("enter your Maths marks:"))
    if Maths<=100:
        print(Maths)
    else:
     comp = int(input("enter your computer marks:"))
    if comp<=100:
        print(comp)
    else:
        print("irralvet number")

 def result():
    print("Name:",name)
    print("ID:", ID)

    obt=urdu+Eng+Maths+comp
    if obt<=400:
        print(obt)
    else:
        print("Irrentranavent Number")
    per=obt/400*100
    print("Percentage:",per)

 print(information())
 print(result())
