n= int(input("enter the value of number="))
digit_sum=0
rev=0
while(n!=0):
    r=n%10 #3,2,1,
    rev=rev*10+r
    digit_sum=digit_sum+r
    n=n//10
print(f" sum of the digits of num={digit_sum} and reverse of the num={rev}")

