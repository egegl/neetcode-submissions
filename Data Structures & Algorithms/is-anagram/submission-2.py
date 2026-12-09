class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d1 = {}
        d2 = {}

        for c in s:
            d1[c] = d1.get(c, 0) + 1
        for c in t:
            d2[c] = d2.get(c, 0) + 1
        
        for k,v in d1.items():
            if d2.get(k) != v:
                return False
            d2.pop(k)
        if len(d2) > 0:
            return False
        return True
        