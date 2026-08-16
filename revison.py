def maxcon(nums,m):
    n=len(nums)
    leni=0
    for i in range(n):
        for j in range(i,n):
            s=0
            for k in range(i,j):
                s+=nums[i]
        if  s==m:
            leni=max(leni,j-i+1)
    return leni
    

nums=[1,1,8,1,1,1]
print(maxcon(nums,3))