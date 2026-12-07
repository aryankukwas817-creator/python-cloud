a={1,2,3}
b=a
c=a.copy()
b.add(4)
c.add(5)
print(a)
print(b)
print(c)
print(a is c , a is b)