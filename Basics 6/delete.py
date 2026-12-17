arr = [5,10,15,20,25,30]
pos = 3
for i in range(pos,len(arr)-1):
    arr[i] = arr[i+1]
print(arr)
