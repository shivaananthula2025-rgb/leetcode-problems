class Solution(object):
    def validStrings(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        ans=[]
        def generate(s):
            if len(s)==n:
                ans.append(s)
                return
            if len(s)==0 or s[-1]!="0":
                generate(s+"0")
            generate(s+"1")
        generate("")
        return ans
        