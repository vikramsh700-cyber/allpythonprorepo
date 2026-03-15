import random

cnumber = random.randrange(1,106)
userinp = int(input("Enter the number :"))

if userinp > cnumber :
    print("computer number is =",cnumber)
    print("computer number is too low:")
elif cnumber > userinp :
         print("computer number is =",cnumber)
         print("computer number is too high:")

else:
       
        print("computer number is =",cnumber)
        print("computer number is equal to user number:")
