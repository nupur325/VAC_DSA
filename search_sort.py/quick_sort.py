def partition(arr,low,high):
    if low>=high:
        return
    pivot = arr[low]
    i  = low+1
    j = high
    while i<=j:
        while(i<=j and arr[i]<=pivot):
            i = i+1
        while(i<=j and arr[j]>pivot):
            j = j-1
        if i<=j:
            arr[i],arr[j] = arr[j],arr[i]
        # else:
        #     break
    arr[low],arr[j] = arr[j],arr[low]
    partition(arr,low,j-1)
    partition(arr,j+1,high)
    #return j
# def quick_sort(arr,low,high):
#     if low < high:
#         pivot_index = partition(arr, low, high)
#         quick_sort(arr, low, pivot_index - 1)
#         quick_sort(arr, pivot_index + 1, high)

arr = [10, 7, 8, 9, 1, 5]
partition(arr, 0, len(arr) - 1)
print(arr)