class Solution:
    def isValid(self, s: str) -> bool:
        ## think about how a stack works! append on top, pop the value off the top

        stack = []
        dict_match = {'}':'{', ']':'[', ')':'('}

        for val in s:
            if val == '{' or val == '[' or val == '(':
                stack.append(val)
            else: 
                if len(stack) > 0:
                    if stack[-1] != dict_match[val]:
                        return False
                    stack.pop()
                else:
                    return False

        if stack == []:
            return True
        else: return False
