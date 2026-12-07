class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        strs.sort()
        res = strs[0]
        for i in range(1, len(strs)):
            if strs[i] == "":
                res = ""
                break
            for j in range(min(len(res), len(strs[i]))):
                if res[j] != strs[i][j]:
                    res = res[0:j]
                    break
                # res = res[0:j+1]

        
        return res
        