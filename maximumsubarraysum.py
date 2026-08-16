def maxsubarray(nums):
    n=len(nums)
    maxi=0
    for i in range(n):
        for j in range(i,n):
            s=0
            for k in range(i,j+1):
                s=s+nums[k]
                maxi=max(s,maxi)
    return maxi
nums=[1,3,-2,-5,3,5]
print(maxsubarray(nums))
#............
def maxsubarray(nums):
    n=len(nums)
    maxi=0
    for i in range(n):
        s=0
        for j in range(i,n):
                s=s+nums[j]
                maxi=max(s,maxi)
    return maxi
nums=[1,3,-2,-5,3,5]
print(maxsubarray(nums))


#..
def maxsubarray(nums):
    n = len(nums)
    maxi = 0
    s = 0
    for i in range(n):
        s = s + nums[i]

        if s > maxi:  
            maxi = s
        if s < 0:      
            s = 0

    return maxi

nums = [1, 3, -2, -5, 3, 5]
print(maxsubarray(nums))  
