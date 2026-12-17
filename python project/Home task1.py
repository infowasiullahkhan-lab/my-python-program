while True:

 name=input("Enter your name:")
 ID=int(input("Enter your ID:"))

 urdu=int(input("enter your urdu marks:"))
 Eng=int(input("enter your English marks:"))
 Maths=int(input("enter your Maths marks:"))
 comp=int(input("enter your computer marks:"))
 Physics=int(input("enter your Physics marks:"))
 Islamt=int(input("enter your Islamt marks:"))
 Quran=int(input("enter your Quran marks:"))

 total=urdu+Eng+Maths+comp+Physics+Islamt+Quran
 per=(total/700*100)

 print("name:",name)
 print("ID:",ID)
 print("total:",total)
 print("persontage:",per)
 print("Average:",(urdu+Eng+Maths+comp+Physics+Islamt+Quran)/7)

 if per>=90:
    print("Grade:"," 'A+'")
    print("Performance:","'out Standing'")

 elif per>=80:
    print("Grade:","'A'")
    print("Performance:", "'Excellent'")

 elif per>=70:
    print("Grade:","'B'")
    print("Performance:", "'Best'")

 elif per>=60:
    print("Grade:","'C'")
    print("Performance:", "'Good'")

 elif per>=50:
    print("Grade:","Pass")
    print("Performance:", "'NEED more heardwork'")

 else:
    print("Failed")
    print("Performance:", "'Try Next time'")
 continue
