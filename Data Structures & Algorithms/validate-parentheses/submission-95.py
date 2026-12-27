class Solution:
    def isValid(self, s: str) -> bool:
        validParantheses = { '}' : '{' , ']' : '[', ')' : '('}
        stack = []

        for c in s:
            if not stack and c in validParantheses:
                return False
            stack.append(c)
            if stack and c in validParantheses and stack[-2] == validParantheses[c]:
                stack.pop()
                stack.pop()

        return stack == []