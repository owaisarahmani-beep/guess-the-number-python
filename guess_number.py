import random

random_num=random.randint(0,100)

while True:
    Number=int(input("Enter a number :"))
    if (random_num==Number):
       print("🎉CONGRATS""\nYOU FIND IT")
       break
    elif(random_num>Number):
       print("Your enter no. is smaller than random no.""\n TRY AGAIN")
    elif(random_num<Number):
       print("Your enter no. is larger than random no.""\n TRY AGAIN")