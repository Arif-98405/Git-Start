'''def rightrotate(arr):
        n=len(arr)
        
        temp=arr[n-1]
        
        for i in range(n-1,0,-1):
            arr[i]=arr[i-1]
        arr[0]=temp
        return arr
arr=[1,2,3,4,5,6]
print(rightrotate(arr))'''
def rightrotate(arr,k):
        n=len(arr)
        k=k%n
        
        temp=arr[n-k:]
        
        for i in range(n-k,0,-1):
            arr[i]=arr[i-1]
        arr[:k]=temp
        return arr
arr=[1,2,3,4,5,6]
print(rightrotate(arr,2))
        
        