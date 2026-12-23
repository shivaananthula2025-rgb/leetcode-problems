class Solution(object):
    def reverseBits(self, n):
        """
        :type n: int
        :rtype: int
        """
        bina=(bin(n)[2:]).zfill(32)
        ans=bina[::-1]
        return int(ans,2)