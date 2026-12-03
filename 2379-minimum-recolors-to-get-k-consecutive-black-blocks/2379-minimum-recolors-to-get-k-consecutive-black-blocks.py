class Solution(object):
    def minimumRecolors(self, blocks, k):
        l, r = 0, 0
        count = 0
        m_count = k
        while r < len(blocks):
            if blocks[r] == "W":
                count += 1
            if r-l+1 == k:
                m_count = min(m_count, count)
                if blocks[l] == "W":
                    count -= 1
                l += 1
            r += 1
        return m_count