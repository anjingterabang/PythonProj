LinkedList = [27,12,24,51,62,None,None,None,None,None,None,None]
LinkedListPointers = [-1,0,1,2,3,4,5,6,7,8,9,10,11,-1]
startPointer = 4
Nullpointer = -1


def find(itemsearch):
    found = False
    for index in range(len(LinkedList)):
        currpointer = LinkedListPointers[index]
        while currpointer != Nullpointer and not found:
            if LinkedList[currpointer] == itemsearch:
                found = True
            else:
                itempointer = LinkedList[currpointer]
        return itempointer
    return itemsearch

item = int(input('enter item to find'))
result = find(item)
if result != -1:
    print('item found')
else:
    print('item not found')