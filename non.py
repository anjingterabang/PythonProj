def binary_search(arr, target):
    comp = 0
    left, right = 0, len(arr) - 1
    while left <= right:
        comp = comp + 1
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
        print('no of comparisons', comp)

    return -1

numbers = [1,2,3,4,5,6,7,8,9,10]
print(numbers)
target = int(input('what number do you want? '))
result = binary_search(numbers, target)
if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")