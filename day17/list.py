class ListNode(object) :
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

    #def reverse(self) :

c = ListNode(3)
b = ListNode(2,c)
a = ListNode(1,b)

curr = a
prev = None
while curr :
    nxt = curr.next
    curr.next = prev
    prev = curr
    curr = nxt

node = c
while node :
    print(node.val)
    node = node.next