class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        stack=[]
        seen={}
        for i in nums2:
            while stack and stack[-1]<i:
                val=stack.pop()
                seen[val]=i
            stack.append(i)
        ans=[]
        for i in nums1:
            if i in seen:
                ans.append(seen[i])
            else:
                ans.append(-1)
        return ans
