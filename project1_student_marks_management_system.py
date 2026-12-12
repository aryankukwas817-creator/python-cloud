marks=[]
while True:
    print("1.add student")
    print("2.display marks")
    print("3.calculate total")
    print("4.calculate average")
    print("5.Exist")
    choice=input("Enter your choice: ")
    if choice=="1":
        value=int(input("Enter marks of students:(0-100)"))
        if (value>=0) and (value<=100):
            marks.append(value)
            print("Marks added successfully..")
        else:
            print("Enter marks between 0 to 100")
    elif choice=="2":
        print("All marks ",marks)
    elif choice=="3":
        print("total marks= ",sum(marks))
    elif choice=="4":
        if len(marks)>0:
            print("Average = ",sum(marks)/len(marks))
    elif choice=="5":
        print("Thank you")
        break
    else:
        print("choice a valide option")