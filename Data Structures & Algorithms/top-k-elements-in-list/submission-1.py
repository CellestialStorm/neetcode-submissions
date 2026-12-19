class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            if n in count:
                count[n] += 1
            if n not in count:
                count[n] = 1
        arr = []
        for _ in range(k):
            el = max(count.values())
            element = [k for k, v in count.items() if v == el]
            arr.append(element[0])
            count.pop(element[0])

        return arr 
        