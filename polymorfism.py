# class ws:
#     def  displayinfo(self,name=''):
#         print("welcome to wscubetech"+name)

# obj = ws()
# obj.displayinfo()
# obj.displayinfo("python") # this is concept of overloading 

#   now following is the concept of overridding 
# class ws:
#     def  displayinfo(self):
#         print("welcome to wscubetech")


# class IIP(ws):
#     def  displayinfo(self):
#         super().displayinfo() # when same name of fxn there then it use for access of parents class
#         print("welcome to IIP")
# obj = IIP()
# obj.displayinfo()

# now in defth we have to understand about overloading and overridding concept 

# class Area:
#     def find_area(self,x=None, y =None):
#         if x!=None and y!=None:
#           print(x*y)

#         elif x!=None   :
           
#            print(x*x)

#         else:   
#              print("Nothing") 

# obj = Area()

# obj.find_area() 
# obj.find_area(10)
# obj.find_area(10,20) 
# # there above is concept of fxn overloading

#  now following is the concept of fxn overridding 

class A:
    def showdata(self):
        print(" hii vikram ")

class B(A):

    def showdata(self):
       print("good morning vikram")

obj = B()
obj.showdata()