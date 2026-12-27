class Solution:
    def isValid(self, s: str) -> bool:
        validParantheses = { '}' : '{' , ']' : '[', ')' : '('}
        stack = []


        for c in s:
            if not stack and c in validParantheses:
                return False
            if c not in validParantheses:
                stack.append(c)
            if c in validParantheses and stack[-1] != validParantheses[c]:
                return False
            if c in validParantheses and stack[-1] == validParantheses[c]:
                stack.pop()
        return not stack
        