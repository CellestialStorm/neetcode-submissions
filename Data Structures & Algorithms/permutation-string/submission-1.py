class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s, e = 0, len(s1)
        store = {}
        if len(s1) > len(s2):
            return False
        for n in s1:
            if n in store:
                store[n] += 1
            else:
                store[n] = 1

        second = {}
        for n in s2[s:e]:
            if n in second:
                second[n] +=1
            else:
                second[n] = 1

        if store == second:
            return True
            
        while e < len(s2):
            if s2[s] in second:
                if second[s2[s]] == 1:
                    second.pop(s2[s])
                else:
                    second[s2[s]] -= 1
            if s2[e] in second:
                second[s2[e]] += 1
            else:
                second[s2[e]] = 1
            e += 1
            s += 1
            if store == second:
                return True
            
        return False