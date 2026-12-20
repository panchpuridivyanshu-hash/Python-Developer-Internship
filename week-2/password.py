import random
import string

le=int(input("enter the password length:"))
ch=string.ascii_letters+string.digits+string.punctuation
password=''.join(random.choice(ch) for _ in range(le))
print("password:",password)