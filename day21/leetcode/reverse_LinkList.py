class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse(head) :
        prev = None
        curr = head
        while curr :
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        

a = ListNode(4)
b = ListNode(3,a)
c = ListNode(2,b)
e = ListNode(1,c)

curr = e
while curr :
    print(curr.val, end="->")
    curr = curr.next
print("None")


reverse(e)
curr = a
while curr :
    print(curr.val, end="->")
    curr = curr.next
print("None")