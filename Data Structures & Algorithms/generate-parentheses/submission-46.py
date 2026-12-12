class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        path = []
        def build():
            if len(path) == 2 * n:
                stack.append(''.join(path))
                return
            for parantheses in '()':
                if (parantheses == '(' and path.count('(') < n) or (parantheses == ')' and path.count(')') < path.count('(')):
                    path.append(parantheses)
                    build()
                    path.pop()
        build()
        return stack