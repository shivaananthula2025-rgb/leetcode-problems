class Solution(object):
    def findIntersectionValues(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        d1={}
        d2={}
        c1,c2=0,0
        for i in nums1:
            d1[i]=d1.get(i,0)+1
        for j in nums2:
            d2[j]=d2.get(j,0)+1
        for key, value in d1.items():
            if key in d2:
                c1+=value


        for key, value in d2.items():
            if key in d1:
                c2+=value
        return [c1,c2]                