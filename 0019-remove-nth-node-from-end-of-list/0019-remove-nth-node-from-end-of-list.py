# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        temp=head
        length=0
        while temp:
            length+=1
            temp=temp.next
        pos=length-n

        if pos==0:
            return head.next

        temp=head
        prev=None

        for i in range(pos):
            prev=temp
            temp=temp.next
        prev.next=temp.next  
        return head    
