class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        length = 0
        maxLength = 0
        for i in nums:
            if i == 1:
                length += 1
            else:
                length = 0
            maxLength = max(maxLength, length)
        return maxLength