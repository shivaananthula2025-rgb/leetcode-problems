class Solution(object):
    def findLucky(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        seen={}
        luck=-1
        for i in arr:
            seen[i]=seen.get(i,0)+1
        for j,k in seen.items():
            if j==k:
                luck=max(luck,j)
        return luck