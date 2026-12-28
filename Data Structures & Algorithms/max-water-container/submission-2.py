class Solution:
    def maxArea(self, heights: List[int]) -> int:
        s, e = 0, len(heights) - 1
        ans = 0
        while s < e:
            t = heights[s] if heights[s] <= heights[e] else heights[e]
            store = t * (e - s)
            if store > ans:
                ans = store

            if heights[s] < heights[e]:
                s += 1
            elif heights[s] > heights[e]:
                e -= 1
            else:
                s += 1
                e -= 1
        return ans