class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        curr = {}
        out = 0
        left = 0
        for i in range(len(s)):
            if s[i] in curr:
                if curr[s[i]] >= left:
                    left = curr[s[i]] + 1
                out = max(out, i-left+1)
                curr[s[i]] = i
            else:
                curr[s[i]] = i
                out = max(out, i - left + 1)
        return out