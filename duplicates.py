'''class Solution():
    def removeDuplicates(self, nums):
        n=len(nums)
        nums.sort()
        count=0
        result=[]

        for i in range(0,n):

            if(nums[i]!=nums[i-1]):
                result.append(nums[i])
                count+=1            
        return result
        
nums=[0,0,3,3,5,6]
print(Solution().removeDuplicates(nums))'''
'''def removeDuplicates( nums):
        n=len(nums)
        i=0
        for j in range(1,n):
                if(nums[j]!=nums[i]):
                        nums[i+1]=nums[j]
                        i=i+1
        return i+1
nums=[0,0,3,3,5,6]
print(removeDuplicates(nums))'''
class Solution():
    def removeDuplicates(self, nums):
        n=len(nums)
        empty_set=set()
        for i in nums:
            empty_set.add(i)
        nums=list(empty_set)
        return nums
nums=[0,0,3,3,5,6]
print(Solution().removeDuplicates(nums))
    


                        
                
        
                    
                      
                      



                   