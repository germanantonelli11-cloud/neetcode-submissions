class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        path = []
        def build(opens, closes):
            if len(path) == 2 * n:
                stack.append(''.join(path))
                return
            if opens < n:                  # rule for '('
                path.append('(')
                build(opens + 1, closes)   # one more open on this path
                path.pop()
            if closes < opens:             # rule for ')'
                path.append(')')
                build(opens, closes + 1)   # one more close on this path
                path.pop()

        build(0, 0)
        return stack