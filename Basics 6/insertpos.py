def insertposition(arr, P, x):
    arr.append(0)
    for i in range (len(arr)-1,P,-1):
        arr[i] = arr[i-1]
        
    arr[P] = x
    arr.pop()
    return arr