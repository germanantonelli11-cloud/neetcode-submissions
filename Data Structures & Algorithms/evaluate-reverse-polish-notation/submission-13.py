class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = '+-*/'
        total = 0

        for c in tokens:
            if c not in operators:
                stack.append(int(c))
                #print(stack)
            if c in operators:
                if c == '+':
                    total = stack[-2] + stack[-1]
                elif c == '-':
                    total = stack[-2] - stack[-1]
                elif c == '*':
                    total = stack[-2] * stack[-1]
                else:
                    total = int(stack[-2] / stack[-1])
                stack.pop()
                stack.pop()
                stack.append(total)
                print(total)
        return stack[-1]