# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def partition(self, head, x):
        """
        :type head: Optional[ListNode]
        :type x: int
        :rtype: Optional[ListNode]
        """
        dummy1=ListNode(0)
        tail1=dummy1
        dummy2=ListNode(0)
        tail2=dummy2
        curr=head
        while curr:
            if curr.val>=x:
                tail2.next=curr
                tail2=tail2.next
                curr=curr.next
            else:
                tail1.next=curr
                tail1=tail1.next
                curr=curr.next
        tail2.next=None
        tail1.next=dummy2.next
        return dummy1.next
        