class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        l = 0
        maxLength = 0
        fruitType = {}

        for r, f in enumerate(fruits):
            fruitType[f] = fruitType.get(f, 0) + 1
            while len(fruitType) > 2:
                fruitType[fruits[l]] -=  1
                if fruitType[fruits[l]] == 0:
                    del fruitType[fruits[l]]
                l += 1

            maxLength = max(r-l +1, maxLength)
        return maxLength
