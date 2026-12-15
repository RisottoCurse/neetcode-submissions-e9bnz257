class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # when comparing two heights, the smaller determines the area
        # use two pointers 

        l = 0
        r = len(heights) - 1
        max_area = 0

        while l < r:
            area = min(heights[l], heights[r]) * (r - l)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
            
            max_area = max(area, max_area)

        return max_area




        