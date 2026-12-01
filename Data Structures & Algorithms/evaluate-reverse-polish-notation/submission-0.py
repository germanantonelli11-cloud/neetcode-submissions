class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        operators = '+-*/'
        total = 0


        for c in tokens:
            if stack != [] and c in operators:
                if c == '+':
                    total = stack[-2] + stack[-1]

                    #print(stack)
                elif c == '-':
                    total = stack[-2] - stack[-1]

                    #print(stack)
                elif c == '*':
                    total = stack[-2] * stack[-1]

                    #print(stack)
                else:
                    total = int(stack[-2] / stack[-1])

                    #print(stack)

                stack.pop()
                stack.pop()
                stack.append(total)
            if c not in operators:
                stack.append(int(c))
        
        return stack[-1]