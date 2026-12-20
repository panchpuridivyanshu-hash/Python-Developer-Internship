#wrie a program to check wheether a number is prime or not
num=int(input("Enter a number:"))
for i in range(2,num):
    if num%i==0:
        print("the number is not a prime.")
        break

    else:
        print("the number is a prime.")
        break
