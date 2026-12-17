
def rotate(arr,k):
    n = len(arr)
    k%=n

    def reverse(left,right):
        while left<right:
            arr[left],arr[right] = arr[right],arr[left]
            left+=1
            right-=1
    reverse(0,n-1)
    reverse(0,k-1)
    reverse(k,n-1)

arr = [1,2,3,4,5,6,7]
rotate(arr,3)
print(arr)