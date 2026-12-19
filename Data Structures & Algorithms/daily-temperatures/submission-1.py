class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][1]: # while stack is not empty
                diff = i - stack[-1][0]
                res[stack[-1][0]] = diff
                stack.pop()
                
            stack.append([i, temp])

        return res







        