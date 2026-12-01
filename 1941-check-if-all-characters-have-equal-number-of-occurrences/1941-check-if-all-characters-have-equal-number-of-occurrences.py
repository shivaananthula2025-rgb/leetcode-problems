class Solution(object):
    def areOccurrencesEqual(self, s):
        """
        :type s: str
        :rtype: bool
        """
        seen={}
        for i in s:
            seen[i]=seen.get(i,0)+1
        return len(set(seen.values()))==1