#wap to check the no. is armstrong
n=int(input("enter the number:"))
count=0
k=n
while(n!=0):
    count+=1
    n=n//10
print(f"digit={count}")
arm=0
m=k
while(k!=0):
    r=k%10
    arm=arm+r**count
    k=k//10
if(arm==m):
    print("armstrong")
else:
    print("not armstrong")