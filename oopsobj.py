# class vikram:
#     a = 10

#     def showvalue(self):
#         self.c = self.a*self.a#fxn ke under varieble banana hai toh bhi argument ka use karna padega
#         print(self.c)
#     def  showvalue1(self): #class ke under method bna sakte hai aur jitna chahe utna method bna sakte hai 
#         print("hii vikram ")

# obj = vikram()# object bna 
# obj.showvalue()# through object fxn or method call huaa        
# obj.showvalue1()# different  fxn of different  method call   

class vikram:
    a = 10
    def __init__(self):# there is concept of constructor
        print("welcome to wscubetech")
    def showvalue(self):
        self.c = self.a*self.a#fxn ke under varieble banana hai toh bhi argument ka use karna padega
        print(self.c)
    def  showvalue1(self): #class ke under method bna sakte hai aur jitna chahe utna method bna sakte hai 
        print("hii vikram ")

obj = vikram()# object bna 
obj.showvalue()# through object fxn or method call huaa        
obj.showvalue1()# different  fxn of different  method call   