class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        if not strs:
            return "_"
        leng = len(strs)
        for s in range(len(strs)):
            if s == leng - 1:
                if strs[s] == "":
                    string += ""
                else:
                    string += f"{strs[s][::-1]}"
            else:
                if strs[s] == "":
                    string += ""
                string += f"{strs[s][::-1]}>@!*"
        return string
    def decode(self, s: str) -> List[str]:
        result = []
        if s == "_":
            return []
        for string in s.split(">@!*"):
            result.append(string[::-1])
        return result