class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        path = []
        opening = { '{' : '}' , '[' : ']', '(' : ')'}

        def build():
            if len(path) == n * 2:
                result.append("".join(path))
                return
            for choice in '()':
                if (choice == '(' and path.count('(') < n) or (choice == ')' and path.count(')') < path.count('(')):
                    path.append(choice)
                    build()
                    path.pop()
        build()
        return result
        