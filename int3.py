a=list(map(int,input("Enter the list: " ).split(",")))
positive=[]
negative=[]
for i in range(len(a)):

    
         if a[i]>0:
             positive.append(a[i])

         else:
             negative.append(a[i])

print("The positive numbers are: ",positive)
print("The negative numbers are: ",negative)             


