def rearrange(nums):
    n=len(nums)
    positive=[]
    negitive=[]
    for i in range(n):
        if nums[i]>0:
            positive.append(nums[i])
        else:
        
            negitive.append(nums[i])
    for i in range(n//2):
        nums[i*2]=positive[i]
        nums[(i*2)+1]=negitive[i]
    return nums
nums=[1,2,-1,5,-2,-3]
print(rearrange(nums))
#.................
def rearrange(nums):
    n = len(nums)
    positiveIndex = 0   # even positions
    negitiveIndex = 1   # odd positions
    
    # make a copy so we don't overwrite while iterating
    result = [0]*n  
    
    for i in range(n):
        if nums[i] > 0:
            result[positiveIndex] = nums[i]
            positiveIndex += 2
        else:
            result[negitiveIndex] = nums[i]
            negitiveIndex += 2
    return result

nums = [1,2,-1,5,-2,-3]
print(rearrange(nums))
#..................len(positives)!=len(negatives)
def rearrange(arr):
    n=len(arr)
    postives=[]
    neagtives=[]
    for i in range(n):
        if nums[i]>0:
            postives.append(nums[i])
        else:
            neagtives.append(nums[i])
    if len(postives)>len(neagtives):
        for i in range(len(neagtives)):
            nums[i*2]=postives[i]
            nums[(i*2)+1]=neagtives[i]
            index=len(neagtives)*2
            for i in range(len(neagtives),len(postives)):
                nums[index]=postives[i]
                index+=1
    if len(postives)<len(neagtives):
        for i in range(len(postives)):
            nums[i*2]=postives[i]
            nums[(i*2)+1]=neagtives[i]
            index=len(postives)*2
            for i in range(len(postives),len(neagtives)):
                nums[index]=neagtives[i]
                index+=1
    return nums
nums=[1,2,-4,-5,3,6,9]
print(rearrange(nums))
                