def rotate(matrix):
    n=len(matrix)
    ans=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            ans[j][(n-1)-i]=matrix[i][j]
    return ans
matrix=[[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
print(rotate(matrix))

#...............
def rotate(matrix):
    n=len(matrix)
    for i in range(0,n):
        for j in range(i+1,n-1):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for i in range(n):
        matrix[i].reverse()
    return matrix
matrix=[[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
print(rotate(matrix))
