# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev, curr, = None, head
        if not curr or not curr.next:
            return None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        curr = prev
        count = 1
        while count <= n:
            if n == 1:
                prev = curr.next
            if count == n - 1:
                curr.next = curr.next.next
            if curr:
                curr = curr.next
            count += 1
        curr = prev
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        return prev
