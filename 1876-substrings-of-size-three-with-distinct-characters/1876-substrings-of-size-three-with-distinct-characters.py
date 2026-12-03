class Solution(object):
    def countGoodSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        l,r=0,0
        count=0
        while r<len(s):
            if r-l+1==3:
                if len(set(s[l:r+1]))==3:
                    count+=1
                l+=1
            r+=1
        return count