'''class Solution:
    def rotateArrayByOne(self, nums,k):
        n=len(nums)
        k=2
        k=k%n
        temp=nums[:k]
        
        for i in range(k,n):
            nums[i-k]=nums[i]
        nums[n-k:]=temp
        return nums
nums=[1,2,3,4,5,6]
s=Solution()
s.rotateArrayByOne(nums,2)
print(nums)'''

'''class Solution:
    def rotateArrayByOne(self, nums,k):
        n=len(nums)
        k=2 
        k=k%n
        def reverseArray(nums,start,end):
            while start <end :
                nums[start],nums[end]=nums[end],nums[start]
                start +=1
                end -=1
        reverseArray(nums,0,k-1)
        reverseArray(nums,k,n-1)
        reverseArray(nums,0,n-1)
        return nums
nums=[1,2,3,4,5,6]
s=Solution()
s.rotateArrayByOne(nums,2)
print(nums)'''
class Solution:
    def rorateArrayByOne(self, nums,k):
        n=len(nums)
        k=2
        k=k%n
        
        nums[:]=nums[-k:]=nums[:-k]
        
        return nums
nums=[1,2,3,4,5,6]
s=Solution()
s.rotateArrayByOne(nums,2)
print(nums)

        




 
        
       