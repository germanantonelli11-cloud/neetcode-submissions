class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        length = 0
        l = 0
        numberOfZeros = 0

        for r, n in enumerate(nums):
            if n == 0:
                numberOfZeros += 1
                #print(numberOfZeros)
            while numberOfZeros > k:
                #print(l, r - l + 1)
                if nums[l] == 0:
                    numberOfZeros -= 1
                l += 1
            #print(nums[l:r+1], numberOfZeros)

            length = max(r - l + 1, length)
            #print(length)
           # print()
        return length