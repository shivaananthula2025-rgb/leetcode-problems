# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        odd=ListNode(0)
        even=ListNode(0)
        tail1=odd
        tail2=even
        curr=head
        index=1
        while curr:
            if index%2==0:
                tail2.next=curr
                tail2=tail2.next
            else:
                tail1.next=curr
                tail1=tail1.next
            index+=1
            curr=curr.next
        tail2.next=None
        tail1.next=even.next
        return odd.next