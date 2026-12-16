class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash = {}
        if len(s) != len(t):
            return False
            
        for c, z in zip(s, t):
            if c in hash:
                hash[c] += 1
            else:
                hash[c] = 1

        for c in t:
            if c not in s:
                return False
            if c in hash:
                hash[c] -= 1

        for a in hash.values():
            if a < 0 or a > 0:
                return False
        return True