def lin_search(arr,query):
    if len(arr)>0:
        for i in range(len(arr)):
         if arr[i] == query:
            return i
         return -1
    else :
       return -2

arr = []
result = lin_search(arr,13)
if result == -1:
    print("Sorry, element not found")
elif result == -2:
   print("Well, the array is empty ")
else:
    print("Element found at ",result+1)