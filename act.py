n=int(input("Enter binary number:"))
def BtD(n):
    res=0
    c=0
    while n>0:
        a=n%10
        res+=a*(2**c)
        c+=1
        n//=10
    print(f"The decimal value is {res}.")
BtD(n)