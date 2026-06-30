a=(list(map(int,input("enter the no").split())))

sum=0
for i in range(len(a)):
     sum+=sum+a[i]
     
sum=sum/len(a)     
print(f"the mean is {sum}")