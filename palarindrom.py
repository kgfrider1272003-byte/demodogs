n=int(input("enter the number:"))
k=n
rev=0
while(n!=0):
    r=n%10
    rev=rev*10+r
    n=n//10
if(k==rev):
    print("palendrom")
else:
    print("not palendrom")
