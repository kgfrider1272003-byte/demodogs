while(True):
    print('''
press 1 for armstrong:
press 2 for palendrom:
press 3 for fibonacci:
press 4 for stop:

''')
    ch=int(input("Enter your choice:"))
    if(ch==1):
        print("armstrong coding")
        n=int(input("Enter the no:"))
        m=n
        cnt=0
        while(n!=0):
            cnt+=1
            n=n//10
        k=m
        arm=0
        while(m!=0):
            r=m%10
            arm=arm+r**cnt
            m=m//10
        if(arm==k):
            print(f"armstrong={arm}")
        else:
            print(f"not armstrong={arm}")


    elif(ch==2):
        print("palendrom")
    elif(ch==3):
        print("fibonacci coding")
    elif(ch==4):
        print("loop stop")
        break
    else:
        print("wrong choice")
        