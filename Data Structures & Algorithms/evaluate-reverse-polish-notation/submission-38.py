class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = '+-*/'
        total = 0
        # if len(tokens) == 1:
        #     return int(tokens[0])
        for c in tokens:
            if c not in operators:
                stack.append(int(c))
                #print(stack)
            else:
                b = stack.pop()
                a = stack.pop()
                if c == '*':
                    total = a * b
                    #stack.append(total)
                elif c == '/':
                    total = int(a / b)
                    #stack.append(total)
                elif c == '+':
                    total = a + b
                    #stack.append(total)
                else:
                    total = a - b
                    #stack.append(total)
                    #print(total)
                stack.append(total)

        return stack[0]