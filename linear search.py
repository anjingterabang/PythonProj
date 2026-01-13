List = [1,2,3,4,5,6,7,8,9,10]
def linear_search(arr,target):
    index = 0
    upperbound = len(arr)
    print(arr)
    target = int(input('what do you want to find? '))
    for index in range(upperbound):
        if target == arr[index]:
            print("found at index", index)
            break
    print('number of comparisons', index)

linear_search(List, 10)