#Funtion is a Block of code type 1)Built-in Function 2) User known function
def test():
    print("hello")
test()

def add(a,b):
    print(a+b)
add(10,20)


def add(a,b):
    return (a+b)
print(add(10,20)
#Local assngin
a=10
def sum(a):
    print(a)
sum(a)


a=10
def sum(a):
    global x
    x=10
    print(x)
    print(a)
sum(a)
print(x)

