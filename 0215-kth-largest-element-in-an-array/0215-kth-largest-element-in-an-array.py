import heapq as h
class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        q=[]
        for i in nums:
            q.append(-i)
        h.heapify(q)
        for i in range(k-1):
            h.heappop(q)
        return -h.heappop(q)