# l =[1,2,3,[4,5,6]]
# print(l[3][2])
# slicing of list 
# l = [1,2,3,"hello",[3,4,5]]
# print(l[4:5])
#   revese string there 
# l = [1,2,3,4,5,6,"Hello"]
# print(l[-1::-1])
# print(l[2],l[6])
# list iteration 
# l = [10,20,30,40,50,60]
# t = len(l)
# print(t)
# for n in range(t-1,-1,-1):
#     print(l[n])

# #  list comprehension 
# l = []
# for n in range(1, 101):
#     l.append(n)
#     print(l)
# #   list comprehension 
# l = [h for h in range(1,101) if h%2==0]
# print(l)
# now different different fun there in list 
l = [20,50,30,60]
#there is logic which is work on implimentation.
l[0] = 90
l.insert(0,10)
print(l)
