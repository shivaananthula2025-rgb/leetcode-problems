class Solution(object):
    def findAnagrams(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: List[int]
        """
        d1={}
        d2={}
        res=[]
        l=0
        r=0
        k=len(p)
        for i in p:
            d1[i]=d1.get(i,0)+1
        while r<len(s):
            d2[s[r]]=d2.get(s[r],0)+1

            if r-l+1==k:
                if d1==d2:
                    res.append(l)

                d2[s[l]]-=1

                if d2[s[l]]==0:
                    del d2[s[l]]
                l+=1
            r+=1
        return res
