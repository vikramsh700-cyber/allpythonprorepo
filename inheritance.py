# class A:
#     def displayA(self):
#         print("welcome to wscubetech A")

# class B(A):
#     # print("welcome to wscubetech B") this is also printing there why?
    
#     def displayB(self):
#             print("welcome to wscubetech B")

# obj = B()
# obj.displayA()
# obj.displayB()   
#  above is the concept of single inheritance

# class A:
#     def displayA(self):
#         print("welcome to wscubetech A")

# class B(A):
#     # print("welcome to wscubetech B") this is also printing there why?
    
#     def displayB(self):
#             print("welcome to wscubetech B")
# class C(B):
#     def displayC(self):
#         print("welcome to wscubetech C")

# obj = C()
# obj.displayA()
# obj.displayB()   
# obj.displayC()   
#  above is the concept of multilevel inheritance
class A:
    def displayA(self):
        print("welcome to wscubetech A")

class B:
    # print("welcome to wscubetech B") this is also printing there why?
    
    def displayB(self):
            print("welcome to wscubetech B")
class C(A,B):
    def displayC(self):
        print("welcome to wscubetech C")

obj = C()
obj.displayA()
obj.displayB()   
obj.displayC() 

#  above is the concept of multiple inheritance