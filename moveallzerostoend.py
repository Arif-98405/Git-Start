'''def moveAnaray(arr):
    n=len(arr)
    temp=[]
    for i in range(n):
        if arr[i]!=0:
            temp.append(arr[i])
    for i in range(0,len(temp)):
        arr[i]=temp[i]
    for i in range(len(temp),n):
        arr[i]=0
    return arr
arr=[1,2,0,0,3,4,5,0]
print(moveAnaray(arr))'''
def moveAnaray(arr):
    n=len(arr)
    j=-1
    for i in range(n):
        if arr[i]==0:
            j=i
            break
    for i in range(j+1,n):
        if arr[i]!=0:
            arr[j]=arr[i]
            j=j+1
    for k in range(j,n):
        arr[k]=0
    return arr
arr=[0, 0, 0, 1, 3, -2]
print(moveAnaray(arr))
        

