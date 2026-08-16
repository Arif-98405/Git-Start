def twoSum(nums, target):
    n = len(nums)
    hash_map = {}
    for i in range(n):
        remaining = target - nums[i]
        if remaining in hash_map:
            return [hash_map[remaining], i]
        hash_map[nums[i]] = i  
    return []   
nums = [2, 6, 5, 8, 11]
print(twoSum(nums, 14))

#...............
def twoSum(nums, target):
    n = len(nums)
    left,right=0,n-1
    while left< right :
        s+=nums[left]+nums[right]
        if s==target:
            return yes
        elif s<target:
            left+=1
        else:
            rght+=1
    return No

