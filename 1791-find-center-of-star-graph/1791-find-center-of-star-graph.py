class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        degree={}
        for v1,v2 in edges:
            degree[v1]=degree.get(v1,0)+1
            degree[v2]=degree.get(v2,0)+1
        for i in degree:
            if degree[i]==len(edges):
                return i