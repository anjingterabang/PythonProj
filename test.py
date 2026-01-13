Mylinkedlist = [27,19,56,42,16,20,None,None,None,None,None,None]
MyLinkedListPointers = [-1,0,1,2,3,4,5,6,7,8,9,10,11,-1]
startPointer = 5
nullPointer = -1
def find(itemSearch):
    found = False
    itemPointer = startPointer
    while itemPointer != nullPointer and not found:
        print('start', itemPointer)
        if Mylinkedlist[itemPointer] == itemSearch:
            found = True
            print('found!')
        else:
            itemPointer = MyLinkedListPointers[itemPointer]
            print('after', itemPointer)
    return itemPointer

itemSearch = int(input('Enter item to find: '))
result = find(itemSearch)