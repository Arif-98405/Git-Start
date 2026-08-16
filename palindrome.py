n=int(input())
x=len(str(n))
temp=n
sum=0
while n>0:
    r=n%10
    sum=sum+r**x
    n=n//2
if(temp==sum):
    print("n is palindrme")
else:
    print("it is not polindrome")