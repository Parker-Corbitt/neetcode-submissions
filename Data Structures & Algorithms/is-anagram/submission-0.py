class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        x = defaultdict(int)
        for i in range(0, len(s)):
            x[s[i]] += 1
            x[t[i]] -= 1
        
        for value in x.values():
            if value != 0:
                return False
        return True