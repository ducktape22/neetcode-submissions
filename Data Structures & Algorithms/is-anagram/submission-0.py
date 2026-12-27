class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        ds = {}
        for letter in s:
            if letter not in ds:
                ds[letter] = 1
            else:
                ds[letter] += 1

        dt = {}
        for letter in t:
            if letter not in dt:
                dt[letter] = 1
            else:
                dt[letter] += 1

        if ds == dt:
            return True
        
        return False