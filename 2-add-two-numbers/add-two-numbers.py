# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        res=ListNode(0)
        temp=res
        carry=0
        while l1 or l2 or carry:
            if l1:
                a=l1.val
            else:
                a=0
            if l2:
                b=l2.val
            else:
                b=0
            total=a+b+carry
            
            temp.next=ListNode(total%10)
            carry=total//10
            temp=temp.next
            if l1:
                l1=l1.next
            if l2:
                l2=l2.next
        return res.next