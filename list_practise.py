a=[1,2,"aryan",'A',26.24]
print(type(a))

for i in a:
      print(" ",a,end="")

a=[2,0,65,48,25]
print(a[2])
print(a[-1])
print(a[-3])

number=[10,20,30,40,50,10]
# x=number.pop(2)
# print(x)
x=number.pop(3)
print(x)
print(number)
numbers = [10, 20, 30, 20, 40]
#print(numbers.index(20))
print(numbers.index(20, 2))

a=[1,2,3,4,5]
b=[6,7,8]
a.append(9)
print(a)

a.extend(b)
print(a)
b.extend(a)
print(b)

a.insert(5,11)
print(a)

a=[1,"aryqn","A",60.25]
# a.append(66.66)
# print(a)
# a.insert(1,2)
# print(a)
b=["aryan",1,2,26.66]
a.extend(b)
print(a)
b.extend(a)
print(b)

a=[1,2,3,"aryan",'A']
print(type(a))
a.append(26.35)
print(a)
b=["kukwas",35,52,66]
a.extend(b)
print(a)
a.insert(3,4)
print(a)
a.remove("aryan")
print(a)
c=a.pop(5)
print(c)
print(a)

z=[1,12,35,6,4,3,2,8,7,9]
z.sort()
print(z)
z.sort(reverse=True)
print(z)
a=[1,25,34,65,22,6,4,3]
for i in a:
    if i%2==0:
        print(i," is even")
    else:
        print(i,"is odd")

