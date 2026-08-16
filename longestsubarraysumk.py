class Solution:
    def longest(self,nums):
        n=len(nums)
        length=0
        target=3
        for i in range(n):
            for j in range(i,n):
                s=0
                for k in range(i,j+1):
                    s=s+nums[k]
                if s==target:length=max(length,j-i+1)
        return length
nums=[1,2,3,1,1,1,1,4,2,3]
print(Solution().longest(nums))
#...............
def longest(nums):
        n=len(nums)
        length=0
        k=3
        sum=0
        right,left=0,0
        while left<=right and sum>k:
             sum-=nums[left]
             left+=1
        if sum==k:
            length=max(length,right-left+1)

        right+=1
        while right<n:

                sum=sum+nums[right]
        return length
nums=[1,2,3,1,1,1,1,3,3]
print(longest(nums))
        
        