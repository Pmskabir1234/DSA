def bin_search(arr,lo,hi,query):
    if len(arr) == 0:
        return -2
    while lo <= hi:
        mid = (lo+hi)//2
        if arr[mid] == query:
            for i in range(lo,mid+1):
                if arr[i] == query: 
                    return i
        elif arr[mid]<query:
            lo = mid + 1
        elif arr[mid]>query:
            hi = mid -1 
    return -1

arr = [1,2,5,5,5,6,7]

result = bin_search(arr,0,len(arr)-1,5)
if result == -1:
    print("Element not found")
elif result == -2:
    print("Well, there's no element in the list bro")
else:
    print("Element found at ",result+1)

    