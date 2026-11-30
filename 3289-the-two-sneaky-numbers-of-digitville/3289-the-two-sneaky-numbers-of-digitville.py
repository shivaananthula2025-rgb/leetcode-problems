class Solution(object):
    def getSneakyNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        seen={}
        res=[]
        for i in nums:
            seen[i]=seen.get(i,0)+1
        for j,k in seen.items():
            if k==2:
                res.append(j)
        return res