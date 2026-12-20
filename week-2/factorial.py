#Write a program to find the factorial of a number.
num=int(input("enter a number:"))

fact=1
if num<0:
    print("Factorial does not exist for negative numbers.")
elif num==0 or num==1:
    print("The factorial of",num , "is 1.")
else:
    for i in range(2,num+1):
        fact=fact*i
    print("The factorial of",num,"is",fact)