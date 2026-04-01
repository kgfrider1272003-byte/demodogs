a=int(input("Enter the coff of x^2:"))
b=int(input("Enter the coff of x:"))
c=int(input("Enter the constant:"))
d=b*b-4*a*c
r1=(-b+d**0.5)/2*a
r2=(-b-d**0.5)/2*a
if(r1==r2):
    print(f"roots are equal r1={r1} and r2={r2}")
elif(r1!=r2):
    print(f"roots are different r1={r1} and r2={r2}")
else:
    print(f"roots are imaginary r1={r1} and r2={r2}")


