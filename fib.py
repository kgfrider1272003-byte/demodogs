n=int(input("Enter the number:"))
i=1
a=-1
b=1
while(i<=n):
    c=a+b
    print(c)
    a=b
    b=c
    i+=1
    