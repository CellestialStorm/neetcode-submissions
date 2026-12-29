class Solution:
    def trap(self, height: List[int]) -> int:
        s, e = 0, len(height) - 1
        f, b = 0, 0
        total = 0
        while s < e:
            if f <= height[s]:
                f = height[s]
            if b <= height[e]:
                b = height[e]
            
            if f < b:
                total += f - height[s]
                s += 1
            else:
                total += b - height[e]
                e -= 1
            # else:
            #     total += 2 * f
            #     s += 1
            #     e -= 1
        return total