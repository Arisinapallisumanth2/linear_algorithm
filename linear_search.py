arr = [12,43,1,42,2]
target = 42

def linear_search(arr,target):
    for i in range(0,len(arr)):
        if arr[i] == target:
            return True
    return False



        
print(linear_search(arr,target))