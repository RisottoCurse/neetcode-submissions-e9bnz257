class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        bracketPairs = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in bracketPairs: #iterates through keys
                if stack and bracketPairs[c] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        return True if not stack else False

        