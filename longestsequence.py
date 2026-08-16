def longestSequence(nums):
    n = len(nums)
    longest = 1   # initialize once, not inside the loop
    
    for i in range(n):
        x = nums[i]
        count = 1
        while x + 1 in nums:
            x = x + 1
            count = count + 1
        longest = max(count, longest)  # update global longest
    
    return longest

nums = [1, 101, 102, 1, 4, 5, 6, 103]
print(longestSequence(nums))  # Output: 


#...............
def longestSequence(nums):
    n = len(nums)
    longest = 1 
    set_arr=set(nums)
    for num in set_arr:
        if (num-1) not in set_arr:
            count=1
            current=num
            while (current+1)  in set_arr:
                count+=1
                current+=1
            longest=max(longest,count)
    return longest
nums = [1, 101, 102, 1, 4, 5, 6, 7]
print(longestSequence(nums)) 
#...
def longestSequence(nums):
    n = len(nums)
    longest = 1 
    count=0
    last_smaller=float('-inf')
    for i in range(n):
        if nums[i-1]==last_smaller:
            count+=1
            nums[i]=last_smaller
        elif nums[i]!=last_smaller:
            count=1
            nums[i]=last_smaller
        longest=max(longest,count)
    return longest
nums = [1, 101, 102, 1, 4, 5, 6, 7]
print(longestSequence(nums)) 

        



