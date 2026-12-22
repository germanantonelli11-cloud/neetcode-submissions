class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        path = []

        def build():
            if len(path) == 2 * n:
                result.append(''.join(path))
                return
            for c in '()':
                if (c == '(' and path.count('(') < n) or (c == ')' and path.count(')') < path.count('(')):
                    path.append(c)
                    build()
                    path.pop()
        build()
        return result