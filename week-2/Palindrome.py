# Write a program to check whether a number is Palindrome Palindrome or not
num=int(input("enter the number:"))
temp=num
rev=0
while num>0:
    dig=num%10
    rev=rev*10+dig
    num=num//10
if temp==rev:
    print("The number is Palindrome")
else:
    print("The number is not Palindrome")

