def bubble_sort(arr):
    n = len(arr)
    compcount = 0
    swapcount = 0
    for i in range(n):
        swapped = False
        print(List)
        for j in range(0, n - i - 1):
            compcount = compcount + 1
            if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                if swapped:
                    swapcount = swapcount + 1
        if not swapped:
            break
    print('no of comparisons =',compcount,'no of swaps =',swapcount)
    return arr

List = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
bubble_sort(List)
