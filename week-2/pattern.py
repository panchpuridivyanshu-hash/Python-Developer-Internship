# Write a program to find the pattern of a number:
num=int(input("Enter a number:"))
for i in range(1,num+1):
    for j in range(1,i+1):
        print("x", end=" ")
    print()
    