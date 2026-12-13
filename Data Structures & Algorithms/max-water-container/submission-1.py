class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights) - 1
        max_water = 0

        while i < j:
            area = min(heights[i], heights[j]) * (j - i)
            max_water = max(max_water, area)

            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1

        return max_water