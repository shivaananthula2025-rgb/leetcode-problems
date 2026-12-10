# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        l=0
        temp=head
        new=[]
        while temp:
            new.append(temp.val)
            temp=temp.next
            l+=1
        c=0
        i=0
        j=l-1
        for i in range(j):
            c=max(c,new[i]+new[j])
            i+=1
            j-=1
        return c