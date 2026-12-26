class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        check = set(nums)
        # for n in nums:
        #     check[n] = n
        ct = 0

        # def check_num(count, num):
        #     if num + 1 not in check:
        #         return 1
        #     if num + 1 in check:
        #         c = check_num(count + 1, num + 1)
        #         c += 1
        #         return c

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
        
        
        
