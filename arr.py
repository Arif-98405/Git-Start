list=[10,30,40,29]
n=len(list)
sum=0
for i in list:
    
    sum=sum+1
    
print(sum)
    
#....................

'''arr=[10,20,48,59]
n=len(arr)
arr.sort()
print(arr[n-1])
'''

arr=[100,94,59,78]
max=arr[0]
n=len(arr)
for i in range(1,n,1):
    if(arr[i]>max):
        max=arr[i]
print(max)



#,....................

arr=[20,94,5869,96]
min=arr[0]
n=len(arr)
for i in range(1,n):
    if(arr[i]<min):
        min=arr[i]
print(min)


#...........
arr=[90,39,59,60]
n=len(arr)
arr.sort()
print(arr[0])
#................
'''arr=[10,30,40,19]
n=len(arr)
for i in range(n,0,-1):
    res=arr[i]
print(res)'''


#................
'''arr=[29,49,7,60]
n=len(arr)
even=0
odd=0
for i in range(0,n):
    if(arr[i]%2==0):
        even+=1
        
    else:
        odd+=1
print(even)
print(odd)'''

#.....................
'''arr=[84,49,59,60]
n=len(arr)
arr.sort()
print(arr[n-2])'''

arr=[10,30,90,69]
n=len(arr)
max=arr[0]
for i in range(n):
    if(arr[i]>max):
        max=arr[i]
        
arr.remove(max)
second_max=arr[0]
for i in range(len(arr)):

    if(arr[i]>second_max):
         second_max=arr[i]
print(second_max)



       

       


