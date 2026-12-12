class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        l = 0
        length = 0

        for r, n in enumerate(nums):
            if n == 0:
                l = r + 1
            length = max(length, r - l + 1)
        return length
