itemList = ['a','f','e','d']
pointlist =[1,0,3,2]
test = ''
for index in range(len(itemList)):
    currpointer = pointlist[index]
    test = itemList[currpointer]
target = input('what do you want to find? ')
for index2 in range(len(itemList)):
    if target == itemList[currpointer]:
        print("found at index", index2)
        break