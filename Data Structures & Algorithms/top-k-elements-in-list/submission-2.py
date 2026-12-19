class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            if n in count:
                count[n] += 1
            if n not in count:
                count[n] = 1
        arr = []
        actual = [[] for _ in range(len(nums) + 1)]
        for t, v in count.items():
            actual[v].append(t)
            
        for n in actual[::-1]:
            for a in n:
                arr.append(a)
        
        return arr[:k]