class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for sign in s:
            if sign in ["}", ")", "]"]:
                if not stack:
                    print(stack)
                    return False
                if sign == "}" and stack[-1] == "{":
                    stack.pop()
                elif sign == ")" and stack[-1] == "(":
                    stack.pop()
                elif sign == "]" and stack[-1] == "[":
                    stack.pop()
                else:
                    return False
            else:
                stack.append(sign)
        return True if not stack else False
