'''class Solution:
    def rotateArrayByOne(self, nums):
        n=len(nums)
        temp=nums[:1]
        for i in range(1,n):
            nums[i-1]=nums[i]
        nums[n-1:]=temp
        return nums
'''
def reverse(arr, start, end):
    while start < end:
       
        arr[start], arr[end] = arr[end], arr[start]
        start += 1
        end -= 1

def leftRotate(arr, d):
    n=len(arr)
    # Step 1: Reverse first d elements
    reverse(arr, 0, d-1)
    # Step 2: Reverse remaining n-d elements
    reverse(arr, d, n-1)
    # Step 3: Reverse entire array
    reverse(arr, 0, n-1)
    return arr

arr=[1,2,3,4,5]

print(leftRotate(arr,3))

                





