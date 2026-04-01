age=int(input("Enter the age:"))
if(age<=12):
    print("child age")
else:
    if(age<=19):
        print("teen age")
    else:
        if(age<=60):
            print("young age")
        else:
            print("old age")