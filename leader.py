def leadersArray(nums):
    n=len(nums)
    result=[]
    for i in range(n):
        leader=True
        for j in range(i+1,n):
            if nums[j]>nums[i]:
                leader=False
                break
        if leader==True:
            result.append(nums[i])
    return result
nums=[1,10,3,4,2,1]
print(leadersArray(nums))
#.............
def leaders(nums):
    n=len(nums)
    maxi=float('-inf')
    ans=[]
    for i in range(n-1,0,-1):
        if nums[i]>maxi:
            ans.append(nums[i])
        maxi=max(maxi,nums[i])
    return ans
nums=[1,10,3,4,2,1]
print(leaders(nums))

