n=int(input("enter the value of number ="))
esum=0
osum=0
start=1

while(start<=n):
    #print(start)
    if(start%2==0):
        esum=esum+start
    else:
        osum=osum+start
    start+=1
print(f"even sum={esum} and odd sum={osum}")

