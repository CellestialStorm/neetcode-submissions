class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        curr_ele = set()
        out = 0
        left = 0
        for i in range(len(s)):
            if s[i] in curr_ele:
                for j in range(left, i):
                    if s[i] == s[j]:
                        curr_ele.remove(s[j])
                        left = j + 1
                        break
                    curr_ele.remove(s[j])
                lent = i - left + 1
                out = max(out, lent)
                curr_ele.add(s[i])
            else:
                curr_ele.add(s[i])
                out = max(out, len(curr_ele))


        return out