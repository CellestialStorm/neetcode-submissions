class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)

        ans = []
        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            if nums[i] > 0:
                break
            s, e = i + 1, len(nums) - 1
            while s < e:
                sums = nums[i] + nums[s] + nums[e]
                if sums == 0:
                    ans.append([nums[i], nums[s], nums[e]])
                    s += 1
                    e -= 1
                    while s < e:
                        if nums[s] == nums[s-1]:
                            s += 1
                        elif nums[e] == nums[e+1]:
                            e -= 1
                        else:
                            break
                elif sums > 0:
                    e -= 1
                else:
                    s += 1
            
        return ans