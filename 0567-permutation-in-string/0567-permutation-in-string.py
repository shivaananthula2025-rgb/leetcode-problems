class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l=0
        r=len(s1)-1
        a=sorted(s1)
        while r<len(s2):
            if a==sorted(s2[l:r+1]):
                return True

            r+=1
            l+=1
        return False
        