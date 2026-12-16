class Solution(object):
    def removeNodes(self, head):

        def reverse(head):
            prev = None
            curr = head

            while curr:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp

            return prev

        head = reverse(head)

        curr = head
        max_val = head.val

        while curr.next:
            if curr.next.val < max_val:
                curr.next = curr.next.next
            else:
                curr = curr.next
                max_val = curr.val

        return reverse(head)