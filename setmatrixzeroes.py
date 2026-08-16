def setMatrixtoZeroes(nums):
    n=len(nums)
    def markrow(i):
        for j in range(n):
            if nums[i][j]==0:
                nums[i][j]=-1
    def markcol(j):
        for i in range(n):
            if nums[i][j]==0:
                nums[i][j]=-1
    for i in range(n):
        for j in range(n):
            if nums[i][j]==0:
                markrow(i)
                markcol(i)
    for i in range(n):
        for j in range(n):
            if nums[i][j]==-1:
                nums[i][j]=0
    return nums
nums=[
    [0, 1, 0],
    [1, 0, 1],
    [0, 1, 0]]
print(setMatrixtoZeroes(nums))

#.......
def setMatrixtoZeroes(matrix):
    n=len(matrix)
    m=len(matrix[0])
    row=[0]*n
    col=[0]*m
    for i in range(n):
        for j in range(m):
            if matrix[i][j]==0:
                row[i]=1
                col[j]=1
    for i in range(n):
        for j in range(m):
            if row[i]==1 or col[j]==1:
                matrix[i][j]=0
                
    return matrix
nums=[
    [0, 1, 0],
    [1, 0, 1],
    [0, 1, 0]]
print(setMatrixtoZeroes(nums))
