n=int(input("Enter the number:"))
i=2
cnt=0
while(i<n):
    if(n%i==0):
        cnt+=1
    i+=1
if(cnt==0):
    print("prime")
else:
    print("not prime")