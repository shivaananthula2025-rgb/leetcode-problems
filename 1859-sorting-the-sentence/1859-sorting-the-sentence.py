class Solution(object):
    def sortSentence(self, s):
        """
        :type s: str
        :rtype: str
        """
        arr=list(map(str,s.split(" ")))
        idx=[]
        ans=""
        for i in range(len(arr)):
            idx.append(arr[i][-1])
            arr[i]=arr[i][:-1]
        res=[""]*len(arr)
        for i in range(len(arr)):
            res[int(idx[i])-1]=arr[i]
        return " ".join(res)