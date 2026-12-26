class Solution:
    def isPalindrome(self, s: str) -> bool:
        t = re.sub(r'[^a-zA-Z0-9]', '', s)
        t = t.lower()
        return True if t == t[::-1] else False
        