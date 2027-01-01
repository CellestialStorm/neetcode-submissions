class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0
        freq = {}
        t_p = 0
        max_freq = 0 
        while r < len(s):
            if s[r] in freq:
                freq[s[r]] += 1
                max_freq = max(max_freq, freq[s[r]])
            else:
                freq[s[r]] = 1
                max_freq = max(max_freq, freq[s[r]])
            if (r-l+1) - max_freq <= k:
                t_p = max(t_p, r-l+1)
                r += 1
            else:
                freq[s[l]] -= 1
                l += 1
                r+=1
        return t_p