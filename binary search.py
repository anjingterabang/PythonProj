List = [1,2,3,4,5,6,7,8,9,10]
def binary_search(arr, key):
    for index in range(len(arr)):
        half = len(arr) // 2
        if arr[half] == key:
            print(f"Found at index {half}")
        elif arr[half] < key:
            half = half + 1
            print('not found')
        else :
            half = half - 1
            print('not found')
binary_search(List, 1)