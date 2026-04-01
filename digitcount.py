#wap program to find number of digit of a input number taken from user
n=int(input("enter the number:"))
count=0
while(n!=0):
    count+=1
    n=n//10
print(f"digit={count}")