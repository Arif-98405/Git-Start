class Solution:
    def sortedAnArray(nums):
        n = len(nums)
        low,mid,high=0,0,n-1
        while mid<= high:
            if(nums[mid]==0):
                nums[low],nums[mid]=nums[mid],nums[low]
                mid+=1
                low+=1
            elif(nums[mid]==1):
                
                mid+=1
            else:
                nums[mid],nums[high]=nums[high],nums[mid]
                high-=1
        return nums
nums=[0,1,1,0,1,2,1,2,0,0,0]
print(Solution.sortedAnArray(nums))
            






'''class Solution:
    def sortedAnArray(nums):
        n = len(nums)
        count0,count1,count2=0,0,0
        for i in range(n):
            if nums[i]==0:
                count0+=1
            elif nums[i]==1:
                count1+=1
            else:
                count2+=1
        index=0
        for i in range(count0):
            nums[index]=0
            index+=1
        for i in range(count1):
            nums[index]=1
            index+=1
        for i in range(count2):
            nums[index]=2
            index+=1
        return nums
nums=[0,1,2,0,1,2,1,2,0,0,0,1]
print(Solution.sortedAnArray(nums))'''

