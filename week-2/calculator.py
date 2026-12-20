# write a program to create a simple calculator:
class calculator:
    def add(self,a,b):
        return a+b
    def sub(self ,a,b):
        return a-b
    def multi(srlf,a,b):
        return a*b
    def div(self,a,b):
        return a/b
    
cal=calculator()
while True:
    print("press-1 for addition")
    print("press-2 for subtraction")
    print("press-3 for Multipication")
    print("press-4 for Division")
    print("press-5 for exits")

    ch=int(input("enter your choice:"))
    if ch==1:
        a=int(input("enter the first number:"))
        b=int(input("enter the second number:"))
        print("the sum is :",cal.add(a,b))    
    elif ch==2:
          a=int(input("enter the first number:"))
          b=int(input("enter the second number:"))
          print("the diffrence is :",cal.sub(a,b))
    elif ch==3:
          a=int(input("enter the first number:"))
          b=int(input("enter the second number:"))
          print("the multiplicaton is ",cal.multi(a,b))
    elif ch==4:
          a=int(input("enter the first number:"))
          b=int(input("enter the second number:"))
          print("the divison is", cal.div(a,b))
    elif ch==5:
         print("good byee")
         exit(0)
    else:
         print("invalid choice:")

    
    
    
    
    