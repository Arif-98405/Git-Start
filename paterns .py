for i in range(5):
    for j in range(5):
        print("*",end=" ")
    print( )
    

#...........
for i in range(5):
    for j in range(i+1):
        print("*",end=" ")
    print()
    #............
n=int(input())
for i in range(n):
    for j in range(n-i):
        print("*",end=" ")
    print()
#...
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print( j,end=" ")
    print()
