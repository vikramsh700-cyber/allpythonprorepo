l = []
c =   int(input('''
      1. push the element in stack. 
      
      2. pop the element in stack.

      3. peek the element in the stack.

      4. Display the element  in the stack. 

      5. Exit from the stack.                    

      '''))
if c == 1:
    n = int(input("Enter the element in the stack :"))
    l.append(n)
    print(l)
elif c==2:
    if len(l)==0:
        print("Empty stack:")
    else:
        p =l.pop(l)
        print(p)
elif c == 3:
    if len(l)==0:
        print("Empty stack:")
    else:
        print("Last stack value:",l[-1])
elif c== 4:
    print("Display stack ",l)
elif c== 5: 
      print("exit from stack:")  