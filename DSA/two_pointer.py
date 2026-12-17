numbers = [1, 2, 4, 6, 8, 10]

target = 14


def find_pair(numbers,target):
    left = 0
    right = len(numbers) - 1
    
    while left < right:
        total = numbers[left] + numbers[right]
        
        if total == target:
            return numbers[left], numbers[right]
        
        if total < target:
            left += 1
        else:
            right -= 1
        
    return None

print(find_pair(numbers,target))