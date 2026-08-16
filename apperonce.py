def findonce(nums):
    n=len(nums)
    for i in range(n):
        num=nums[i]
        count=0
        for j in range(n):
            if nums[j]==num:
                count+=1
        if(count==1):
            return num
nums=[1,1,2,3,3,4,4]
print(findonce(nums))
#..............
def findonce(nums):
    n=len(nums)
    hash=[0]*(max(nums)+1)
    for i in range(n):
        hash[nums[i]]+=1
    for i in range(1,len(hash)):
        if(hash[i]==1):
            return i
nums=[1,1,2,2,3,4,4]
print(findonce(nums))
#...........
def findonce(nums):
    n=len(nums)
    xor=0
    for i in range(n):
        xor=xor^nums[i]
    return xor
nums=[1,1,2,3,3,4,4]
print(findonce(nums))

