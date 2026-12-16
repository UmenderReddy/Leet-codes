# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        dummy=ListNode(0)
        temp=dummy
        temp.next=head

        f=head
        s=f.next
        while f and s:
            f.next=s.next
            s.next=f
            temp.next=s

            temp=f
            f=temp.next
            s=f.next if f else None
        return dummy.next