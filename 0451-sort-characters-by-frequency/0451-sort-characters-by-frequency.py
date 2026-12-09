class Solution:
    def frequencySort(self, s: str) -> str:
        seen={}
        for i in s:
            seen[i]=seen.get(i,0)+1
        res=[]
        for j,k in sorted(seen.items(),key=lambda item:item[1],reverse=True):
            res.append(j*k)
        return "".join(res)
