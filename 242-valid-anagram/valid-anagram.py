class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        T = sorted(t)
        S = sorted(s)
        if S == T:
            return True
        
        return False