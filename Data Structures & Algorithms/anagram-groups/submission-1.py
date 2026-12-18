class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lst = {}

        for n in strs:
            sort = "".join(sorted(n))

            if sort not in lst:
                lst[sort] = []

            lst[sort].append(n)
        return list(lst.values())