class ListNode(object) :
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next



    def middleNode(self, head):
        curr = head
        curr2 = head
        curr3 = head
        count = 0
        while curr :
            count += 1
            curr = curr.next
        if count % 2 == 0 :
            for i in range(count//2) :
                curr2 = curr2.next
            
            return curr2
        else :
            for i in  range((count // 2 ) + 1) :
                curr3 = curr3.next
            return curr3

def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head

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

