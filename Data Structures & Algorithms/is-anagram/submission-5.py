class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash = {}
        if len(s) != len(t):
            return False

        for c in s:
            hash[c] = hash.get(c, 0) + 1

        for c in t:
            if c not in hash:
                return False

            hash[c] -= 1

            if hash[c] < 0:
                return False
        return True