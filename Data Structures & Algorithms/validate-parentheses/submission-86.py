class Solution:
    def isValid(self, s: str) -> bool:
        validParantheses = { '}' : '{' , ']' : '[', ')' : '('}
        stack = []


        for c in s:

            if not stack and c in validParantheses:
                return False
            stack.append(c)
            #print(stack)
            if stack and c in validParantheses and stack[-2] == validParantheses[c]:
                stack.pop()
                stack.pop()


            # if c not in validParantheses:
            #     stack.append(c)
            # if stack and c in validParantheses and stack[-1] == validParantheses[c]:
            #     stack.pop()


        # for c in s:
        #     if c not in validParantheses:
        #         stack.append(c)
        #     else:
        #         while stack and c == validParantheses[c]:
        #             stack.pop()
        #             stack.pop()
        #     print(stack)

        return stack == []
        