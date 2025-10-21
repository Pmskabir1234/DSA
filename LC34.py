# we will return the first and last location of duplicate or repeating number
# to get the solution we will be using binary search two times, to fin the fisrt occurance & to find the last occurance 

def bin_search(arr,query,lo,hi,condition):
    while lo <= hi:
        mid = (lo + hi)//2
        res = condition(mid)
        if res == 'found':
            return mid
        elif res == 'left':
            hi = mid - 1
        elif res == 'right':
            lo = mid + 1
    return -1

def first_pos(arr,query):
    def condition(mid):
        if arr[mid] == query:
            if mid > 0  and arr[mid-1] == query:
                return 'left'
            return 'found'
        elif arr[mid] < query:
            return 'right'
        else:
            return 'left'
    return bin_search(arr,query,0,len(arr)-1,condition)

def last_pos(arr,query):
    def condition(mid):
        if arr[mid] == query:
            if mid < len(arr) -1  and arr[mid+1] == query:
                return 'right'
            return 'found'
        elif arr[mid] > query:
            return 'left'
        else:
            return 'right'
    return bin_search(arr,query,0,len(arr)-1,condition)

def first_last(arr,query):
    return first_pos(arr,query),last_pos(arr,query)


arr = [1,2,4,4,5,6,7]
a,b = first_last(arr,9)

print("here's the answer ", a,b)