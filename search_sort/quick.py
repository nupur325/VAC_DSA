#krushnakanth
def partition(arr,start,end):
    idx=start-1
    pivot=arr[end]
    for j in range(start,end):
        if (arr[j]<=pivot):
            idx+=1
            arr[j],arr[idx]=arr[idx],arr[j]
    idx+=1
    arr[idx],arr[end]=arr[end],arr[idx]
    return idx

def quick_sort(arr,start,end):
    if start<end:
        pivotidx=partition(arr,start,end)
        quick_sort(arr,start,pivotidx-1)
        quick_sort(arr,pivotidx+1,end)

arr=[2,3,9,1,3,5,4]
quick_sort(arr,0,len(arr)-1)
print(arr)