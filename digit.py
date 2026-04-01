n=int(input("enter the number="))
digit_sum=0

while(n!=0):
    r=n%10 #3,2,1
    digit_sum=digit_sum+r
    n=n//10 
print(f"sum of a digit  of a number={digit_sum}")