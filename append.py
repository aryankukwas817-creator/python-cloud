list=[1,2,3,4]
b=40
new_list=[0]*(len(list)+1)
for i in range(len(list)):
    new_list[i]=list[i]
new_list[len(list)]=b

print(new_list)

#this function is used for append function ,,,both are used for same purpose