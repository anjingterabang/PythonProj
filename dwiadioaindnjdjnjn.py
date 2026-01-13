MylinkedList= [27,19,56,42,16,None,None,None,None,None,None,None]
MyLinkedListPointers = [-1,0,1,2,3,4,5,6,7,8,9,10,11,-1]
startPointer = 4
nullPointer = -1

def find(itemSearch):
    found = False
    itemPointer = startPointer
    while itemPointer != nullPointer and not found:
        if MyLinkedList[itemPointer] == itemSearch:
            found = True
        else:
            itemPointer = MyLinkedListPointers[itemPointer]
    return itemPointer

itemSearch = int(input('Enter item to find: '))
result = find(itemSearch)
if result != -1:
    print('Item found')
else:
    print('Item not found')
