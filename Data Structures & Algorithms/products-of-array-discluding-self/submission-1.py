class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        s = 1
        count = 0
        for n in nums:
            if n == 0:
                count += 1
                continue
            s *= n
        if count >= 2:
            return [0] * (len(nums))
        ans = []
        for n in nums:
            if n == 0:
                ans.append(int(s))
            elif count != 0:
                ans.append(0)
            else:
                ans.append(int(s/n))
        return ans