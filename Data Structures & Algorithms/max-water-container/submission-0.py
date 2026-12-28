class Solution:
    def maxArea(self, heights: List[int]) -> int:
        s, e = 0, len(heights) - 1
        ans = []
        while s < e:
            t = min(heights[s], heights[e])
            store = t * (e - s)
            ans.append(store)

            if heights[s] < heights[e]:
                s += 1
            elif heights[s] > heights[e]:
                e -= 1
            else:
                s += 1
                e -= 1
        return max(ans)