class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        check = set(nums)
        ct = 0

        for n in check:
            if n - 1 in check:
                continue
            c = 1
            while n+1 in check:
                c += 1
                n = n + 1
            if c > ct:
                ct = c
        
        return ct
        
        
        
