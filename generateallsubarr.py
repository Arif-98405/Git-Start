def longest(nums):
        n=len(nums)
        result=[]
        for i in range(n):
            for j in range(i,n):
                  result.append(nums[i:j+1])
        return result
                  
nums=[1,1,2,3,4,5,5,4]
print(longest(nums))