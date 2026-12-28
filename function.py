def print_data():
    print("this is function")
    a=10
    b=20
    c=a+b
    print("addition = ",c)


print_data()
print_data()
#print_data()

#def function is used when we want that output in oredred manner

def addition():
    a=10
    b=20
    c=a+b
    print("Addition = ",c)

def substraction():
    a=55
    b=32
    c=a-b
    print("substitution =",c)

choice=input("enter any number: ")
if choice=="1":
    addition()
elif choice=="2":
    substraction()
