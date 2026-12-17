# arr = [5,10,15,20,25]
# arr.insert(2,0)
# arr.pop()
# print(arr)

arr = [5,10,15,20,25]
pos = 2
insert = 0
for i in range(len(arr)-1,pos,-1):
    arr[i] = arr[i-1]
arr[pos] = insert
print(arr)