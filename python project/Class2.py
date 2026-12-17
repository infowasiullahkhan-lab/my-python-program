a=('                                     pakistan')
print(a.strip())#its is used for removing extra space
a="abdara road peshawer"
print(a.replace("abdara","ABDARA"))#it is used for replacement of a word
txt="My name is {} I am the Student of {} I am {} years old"#{} its called "plus holder"
name="Wasi ullah"
Class="1st year"
age="18"
print(txt.format(name,Class,age))#its used as a fill in the blanks
x=["ali","ahmad","Abdullah","wasi ullah"]
print(x)#it is used for "forward accessing".
print(x[0])#it is used for "forward accessing".
print(x[1])#it is used for "forward accessing".
print(x[2])

print(x)#it is used for "Backward accessing".
print(x[-1])#it is used for "Backward accessing".
print(x[-2])#it is used for "Backward accessing".
"""NOTE: in forward accessing the number of location is start from(0) but in backward accessing it is
start from (-1)"""
x[2]="Mustafa"
print(x[2])#it is used changing value list/Replacement
x=["ali","Ahmad","Mustafa"]
print(x)
x.append("wasi")#it is used for Insert value to the list
print(x)
x.insert(1,"khan")#it is used for Insert value in a specific Location
print(x)
