class Solution(object):
    def maxFrequencyElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        seen={}
        total=0
        for i in nums:
            seen[i]=seen.get(i,0)+1
        m=max(seen.values())
        for j in seen.values():
            if m==j:
                total+=j
        return total