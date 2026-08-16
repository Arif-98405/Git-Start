class Solution:
    def largestElement(self, nums):
        n=len(nums)
        max_value=nums[0]
        for i in range(n):
            if max_value<nums[i]:
                max_value=nums[i]
        nums.remove(max_value)
        second_max=nums[0]
        for i in range(n):
            if(second_max<nums[i]):
                second_max=nums[i]
        return second_max
nums=[10,3,49,59]
print(Solution().largestElement(nums))