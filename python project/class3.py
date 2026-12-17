x=[10,20,30,40,50]
x.remove(20)
print(x)
x.pop(0)#it remove Element from list by your choice
print(x)
x.clear()#it remove all the Element from list but doesn't remove squair brakit []
print(x)
del(x)
x=[10,20,30,40,50]
x[2:3]
print(x[0:3])#it is a "simple accessing" NOTE: the last number is (-1)
print(x[0])#it is a "simple accessing"
print(x[1::3])#its is used for Jump from one value to another (it's called "Positive Index")
print(x[-5::2])#its is used for Jump from one value to another (it's called "Negitive Index")

"""Membership operator"""
print(10 in x)#it's used for "Identification" of Element is present in list NOTE: it give output in true/false
print(20 not in x)#it's used for "Identification" of Element is not present in list
