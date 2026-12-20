import random
guessNum=random.randint(1,100)


while True:
    num=int(input("enter the number:"))
    if num==guessNum:
       print("congratulation!!,you guessed it")
       exit(0)
    elif num < guessNum:
       print("To low!!")
    else :
       print("To high!!")