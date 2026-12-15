class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        length = 0
        maxLength = 0

        for n in nums:
            if n == 1:
                length += 1
            
            maxLength = max(length, maxLength)
            if n == 0:
                length = 0
        return maxLength