import random as RD
x = RD.randint(0,10)
a = 1
while a == 1:
    user = int(input("Guess the no. : "))
    if x == user:
        print("You are correct")
        a = 0
    else:
        print("Wrong")
    
