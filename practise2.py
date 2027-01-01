# def cube():
#     a=int(input("Enter number"))
    
#     b=a*a*a
#     print("cube is ",b)
# cube()



def calci():
   
    choice=int(input("Enter No."))
    if choice==1:
        a=int(input("enter number"))
        c=a*a
        print("square root is ",c)
    elif choice==2:
        b=int(input("enter number"))
        d=b*b*b
        print("cube root is ",d)
    elif choice==3:
        g=int(input("enter no"))
        sec_no=int(input("enter number"))
        f=g%sec_no
        print("reminder is ",f)
    else:
        print("wrong option choosed")
            
calci()