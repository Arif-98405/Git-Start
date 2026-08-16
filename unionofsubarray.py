def unionArray(arr1, arr2):
    n1 = len(arr1)
    n2 = len(arr2)
    union_set = set()
    i, j = 0, 0

    while i < n1 and j < n2:
        if arr1[i] < arr2[j]:
            union_set.add(arr1[i])
            i += 1
        elif arr2[j] < arr1[i]:
            union_set.add(arr2[j])
            j += 1
        else:  # equal
            union_set.add(arr1[i])
            i += 1
            j +=1   

    while i < n1:
        union_set.add(arr1[i])
        i += 1      

    while j < n2:
        union_set.add(arr2[j])
        j += 1      

    union_array = list(union_set)
    return union_array

arr1 = [1, 4, 6, 7]
arr2 = [1, 2, 3, 4, 5]
print(unionArray(arr1, arr2))
