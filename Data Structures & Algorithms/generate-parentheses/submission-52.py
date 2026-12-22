class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        path = []

        def build(opens, closes):
            if len(path) == 2 * n:
                result.append(''.join(path))
                return
            # for c in '()':
            if opens < n:
                path.append('(')
                build(opens + 1, closes)
                path.pop()
            if closes < opens:
                path.append(')')
                build(opens, closes + 1)
                path.pop()
                # if (c == '(' and path.count('(') < n) or (c == ')' and path.count(')') < path.count('(')):
                #     path.append(c)
                #     build()
                #     path.pop()
        build(0, 0)
        return result