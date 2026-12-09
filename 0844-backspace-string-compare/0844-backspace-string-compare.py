class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        l1=[]
        l2=[]
        for i in s:
            
            if i!='#':
                l1.append(i)
            elif l1:
                l1.pop()
        for i in t:
            if i!='#':
                l2.append(i)
            elif l2:
                l2.pop()
        return l1==l2