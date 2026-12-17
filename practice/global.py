def binary_search(values,target):
    left = 0
    right = len(values) -1
    
    while left <= right:
        mid = (left + right) //2
        
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1




amounts = [100, 200, 300, 400, 500, 600, 700]

index = binary_search(amounts, 600)

print(index)