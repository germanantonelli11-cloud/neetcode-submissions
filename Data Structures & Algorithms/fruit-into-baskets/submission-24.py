class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        l = 0
        stack = []
        count = {}
        length = 0

        for r, fruit in enumerate(fruits):
            count[fruit] = count.get(fruit, 0) + 1
            #if count[]
            print(count)
            if len(count) > 2:
                count[fruits[l]] -= 1
                if count[fruits[l]] == 0:
                    del count[fruits[l]]
                l += 1
            length = max(r - l + 1, length)
        return length
