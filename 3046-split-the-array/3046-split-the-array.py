class Solution(object):
    def isPossibleToSplit(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        seen={}
        for i in nums:
            seen[i] = seen.get(i, 0) + 1
        for j in seen.values():
            if j>2:
                return False
        return True
        