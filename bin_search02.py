# we are given a list of numbers obtained by rotating a sorted list, now find the min no. of time
#  the list was rotated and yeah also it should have the worst time complexity of O(log N) where
#  N is the length of list and we can assume that it has no duplicate values

def rot_counter(arr):
    lo, hi = 0,len(arr)-1
    if arr[lo] <= arr[hi]:
        return 0                    #since the array is already sorted, there's no rotation
    
    while lo <= hi:
        mid = (lo + hi)//2
        next_idx = (mid + 1) % len(arr)
        prev_idx = (mid - 1 + len(arr)) % len(arr)

        if arr[next_idx] > arr[mid] and arr[prev_idx] > arr[mid]:
            return mid
        elif arr[lo] < arr[mid]:
            lo = mid + 1            #since the left half is sorted, min will be in right half
        else:
            hi = mid - 1            #since the right half is sorted, min will be in left half


arr = [2,3,4,0,1]
res = rot_counter(arr)
print(res)