#wap to find the sum of factorial
n=int(input("enter the number=\t"))
fact=1
fsum=0
i=1
while(i<=n):
    fact=fact*i
    fsum=fsum+fact
    i+=1
print(fact)
print(fsum)