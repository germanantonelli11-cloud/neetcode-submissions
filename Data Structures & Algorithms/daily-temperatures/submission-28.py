class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):

            while stack and t > temperatures[stack[-1]]:
                result[stack[-1]] = i - stack[-1]
                stack.pop()
            #print(stack, result)
            stack.append(i)
        return result

            
        #     '''           
        #     j = i + 1

        #     while j <= len(temperatures) and t < temperatures[j]:
        #         j += 1
        #     if temperatures[j] > t:
        #         result[i] = j - i
        #     print(stack, i , j, result)
        # return result'''
