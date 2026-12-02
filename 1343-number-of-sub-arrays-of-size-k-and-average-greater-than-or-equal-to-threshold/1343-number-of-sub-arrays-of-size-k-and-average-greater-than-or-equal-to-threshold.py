class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        l, r = 0, 0
        count = 0
        total = 0
        while r < len(arr):
            total += arr[r]
            if r - l + 1 == k:
                if total >= threshold * k:
                    count += 1
                total -= arr[l]
                l += 1
            r += 1
        return count