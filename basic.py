n=int(input())
if n%2==0:
    print("even")
else:
    print("odd2")
#.......................
n=int(input())
factorial=1
if n<1:
    print("no factorial")
elif n==0:
    print("factorial is 1")
else:


    for i in range(1,n+1):
      
      factorial=factorial*i
print(factorial)

#................
n=int(input())
count=0
while n!=0:
      
      n//10
      count=count+1
print(count)