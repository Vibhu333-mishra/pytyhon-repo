# a=(list(map(int,input("enter list").split())))
# greater=a[0]
# secgreater=a[0]
# a=list(set(a))
# for i in range(len(a)):
#     if a[i]>greater:
#          secgreater=greater
#          greater=a[i]
         
#     elif a[i]<greater and a[i]>secgreater:
#         secgreater=a[i]  
       

# print(f"greater no is {greater}")              
# print(f"second greater no is {secgreater}")              




a=(list(map(int,input("enter list").split())))

a=list(set(a))
a.sort()

print(f"the smallest is: {a[0]}")
print(f"the second smallestt is  {a[1]}")
print(f"the greatest is  {a[-1]}")
print(f"the second greatest is  {a[-2]}")
