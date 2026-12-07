class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        one = {}
        other = {}
        for i in range(len(s)):
            one[s[i]] = one.get(s[i], 0) + 1
            other[t[i]] = other.get(t[i], 0) + 1

        return one == other


        


        