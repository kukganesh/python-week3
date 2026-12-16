'''
# problem 19
class ListNode(object):
    def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

    def removeNthFromEnd(self, head, n):
        if not curr.next:
            return []
        count = 0
        curr = head 
        while curr :
            count += 1
            curr = curr.next
        target = count - n
        count = 0
        curr = head
        while curr and count != target - 1:
            count += 1
            curr = curr.next
        curr.next = curr.next.next
        return head

d = ListNode(4)
c = ListNode(3,d)
b = ListNode(2,c)
a = ListNode(1,b)

k = a.removeNthFromEnd(a,3)

head = a
while head :
    print(head.val,end="->")
    head = head.next
print("None")
'''

#problem 1047
s = "abbaca"

stack = []
for i in s :
    print(stack)
    if stack and i == stack[-1] :
        stack.pop()
    else :
        stack.append(i)
    s = "".join(stack)
print(stack,s )