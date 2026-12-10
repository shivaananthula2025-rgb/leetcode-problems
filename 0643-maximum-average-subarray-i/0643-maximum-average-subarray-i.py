class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l=0
        r=0
        avg=0
        m_a=float('-inf')
        s=0
        while r<len(nums):
            s+=nums[r]

            if r-l+1==k:
                avg=float(s/k)
                m_a=max(avg,m_a)
                s-=nums[l]
                l+=1
            r+=1
        return m_a