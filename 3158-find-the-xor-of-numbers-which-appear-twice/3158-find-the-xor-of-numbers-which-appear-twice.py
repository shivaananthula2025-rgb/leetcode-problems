class Solution(object):
    def duplicateNumbersXOR(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        seen = {}
        res = 0

        for i in nums:
            seen[i] = seen.get(i, 0) + 1

        for key, value in seen.items():
            if value == 2:
                res = res ^ key

        return res