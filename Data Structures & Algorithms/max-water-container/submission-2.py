class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # need to track index (width) and number (height)
        # start at edges and converge inwards with l/r pointers

        l = 0
        r = len(heights) - 1
        max_area = 0

        # [1,7,2,5,4,7,3,6]

        while l < r:
            left_num = heights[l]
            right_num = heights[r]
            height = min(left_num, right_num)
            width = r - l
            working_max = height * width
            if working_max > max_area:
                max_area = working_max
            
            # move the shorter pointer
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return max_area