class Solution:
    def trap(self, height: List[int]) -> int:
        s, e = 0, len(height) - 1
        f, b = height[s], height[e]
        total = 0
        while s < e:
            if f < b:
                total += f - height[s]
                s += 1
                if height[s] > f:
                    f = height[s]
            else:
                total += b - height[e]
                e -= 1
                if height[e] > b:
                    b = height[e]
        return total