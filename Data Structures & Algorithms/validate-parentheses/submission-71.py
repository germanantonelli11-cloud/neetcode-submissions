class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        opening = { '{' : '}' , '[' : ']', '(' : ')'}

        for c in s:
            if c in opening:
                stack.append(c)
            else:
                print(c)
                if stack != [] and opening[stack[-1]] == c:
                    stack.pop()
                else:
                    return False

        return stack == []