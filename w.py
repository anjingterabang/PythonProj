class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

def traverseandprint(head):
  currentNode = head
  while currentNode:
    print(currentNode.data, end=" -> ")
    currentNode = currentNode.next
  print("null")

def insertNodeAtPosition(head, newNode, position):
  if position == 1:
    newNode.next = head
    return newNode

  currentNode = head
  for _ in range(position - 2):
    if currentNode is None:
      break
    currentNode = currentNode.next

  newNode.next = currentNode.next
  currentNode.next = newNode
  return head

def deleteSpecificNode(head, nodeToDelete):
  if head == nodeToDelete:
    return head.next

  currentNode = head
  while currentNode.next and currentNode.next != nodeToDelete:
    currentNode = currentNode.next

  if currentNode.next is None:
    return head

  currentNode.next = currentNode.next.next

  return head


node1 = Node(7)
node2 = Node(11)
node3 = Node(67)
node4 = Node(89)
node5 = Node(1011)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

def itemsearch(head, target):
    currentNode = head
    while currentNode:
        if currentNode.data == target:
            print('found')
        currentNode = currentNode.next
    return None

print('before insertion')
traverseandprint(node1)

newNode = Node(6)
insertNodeAtPosition(node1, newNode, 2)

print('after insertion')
traverseandprint(node1)

item = int(input('Enter a number: '))
itemsearch(node1, item)

deleteSpecificNode(node1, node2)

traverseandprint(node1)