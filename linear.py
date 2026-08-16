def linearSearch(arr):
    n=len(arr)
    target=int(input())
    for i in range(n):
        if arr[i]==target:
             print("found")
             return i
    print("not found")
    return -1
arr=[1,3,5,6,7]
print(linearSearch(arr))
            
    