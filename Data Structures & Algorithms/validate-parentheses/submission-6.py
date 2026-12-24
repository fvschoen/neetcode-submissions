class Solution:
    def isValid(self, s: str) -> bool:
        
        pairs = {")":"(", "}":"{", "]":"["}
        stack = []

        for c in s:
            if c not in pairs.keys():
                stack.append(c)
            elif not stack or stack[-1] != pairs[c]:
                return False
            else: stack.pop()
        return not stack