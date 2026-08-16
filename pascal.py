def ncr(n,r):
    result=1
    
    for i in range(r):
        result=result*(n-i)
        result=result//(i+1)
    return result
def pascalTriangle(n):
    ans = []
    for row in range(1, n+1):
        tempList = []
        for col in range(1, row+1):
            tempList.append(ncr(row-1, col-1))
        ans.append(tempList)
    return ans
rows=6
print(pascalTriangle(rows))





def pascalRow(n):
    ans=1
    row=[ans]
    for i in range(1,n):
        ans=ans*(n-i)
        ans=ans//(i)
        row.append(ans)
    return row
print(pascalRow(6))
#.......
