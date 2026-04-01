#wap to print reverse taken from user
n=int(input("Enter the number="))
digit_sum=0
rev=0
while(n!=0):
    r=n%10 #3,2,1
    rev=rev*10+r
    digit_sum=digit_sum+r
    n=n//10
print(f"sum of a digit of a number= {digit_sum} and reverse of a number={rev}")