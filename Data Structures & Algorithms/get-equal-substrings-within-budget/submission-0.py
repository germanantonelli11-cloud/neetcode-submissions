class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        l = 0
        length = 0
        maxLength = 0
        total = 0
        cost = []

        
        for r, char in enumerate(s):
            cost.append(abs(ord(s[r]) - ord(t[r])))
            total = total + cost[r]
            while total > maxCost:
                # total = sum(cost)
                # print(total)
                total -= cost[l]
                l += 1
            maxLength = max(maxLength, r - l + 1)
        return maxLength