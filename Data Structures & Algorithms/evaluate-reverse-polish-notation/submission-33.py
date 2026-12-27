class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = '+-*/'
        total = 0
        if len(tokens) == 1:
            return int(tokens[0])
        for c in tokens:
            if c not in operators:
                stack.append(int(c))
                #print(stack)
            else:
                if c == '*':
                    total = stack[-2] * stack[-1]
                    stack.pop()
                    stack.pop()
                    stack.append(total)
                elif c == '/':
                    total = int(stack[-2] / stack[-1])
                    stack.pop()
                    stack.pop()
                    stack.append(total)
                elif c == '+':
                    total = stack[-2] + stack[-1]
                    stack.pop()
                    stack.pop()
                    stack.append(total)
                else:
                    total = stack[-2] - stack[-1]
                    stack.pop()
                    stack.pop()
                    stack.append(total)
                    #print(total)

        return total