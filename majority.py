def majority(nums):
    n=len(nums)
    for i in range(n):
        count=0
        for j in range(n):
            if nums[j]==nums[i]:
                count+=1
        if count >n//2:
            return nums[i]
    return -1
nums=[2,2,3,3,1,2,2]
print(majority(nums))

#.........
def majority(nums):
    n=len(nums)
    freq={}
    for num in nums:
        if num in freq:
            freq[num]+=1
        else:
            freq[num]=1
    if freq[num]>n//2:
        return num
nums=[2,2,3,3,1,3,3]
print(majority(nums))
#....
def majority(nums):
    n=len(nums)
    el=None
    count=0
    for num in nums:
        if count==0:
            el=num
            count=1
        elif count==num:
            count+=1
        else:
            count-=1
    count1=0
    for num in nums:
        if num==el:
            count1+=1
    if count1>n//2:
        return el
    return -1
nums=[2,2,3,3,1,3,3]
print(majority(nums))

        