class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        expected_sum = n * (n+1) // 2   # sum of 0..n
        actual_sum = sum(nums)
        return expected_sum - actual_sum

nums = [0, 2, 3, 1, 4]
sol = Solution()
print(sol.missingNumber(nums))   # Output: 5

#........
def missingNumber(nums):
        n = len(nums)
        hash_map=[0]*(n+1)
        for i in range(n):
             hash_map[nums[i]]=1
        for i in range(1,n+1):
             if hash_map[i]==0:
                  return i
nums = [0, 2, 3, 1, 4]
print(sol.missingNumber(nums)) 
             


