def maxconsecutives(nums):
    n=len(nums)
    max1=0
    count=0
    for i in range(n):
        if nums[i]==1:
            count+=1
            max1=max(max1,count)
        else:
            count=0
    return max1
nums=[1,1,1,0,1,1,1,1,0,1]
print(maxconsecutives(nums))
