class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res += str(len(string)) + "/" + string 
        return res
                
            
    def decode(self, s: str) -> List[str]:
        res = []
        l = 0
        curr_num = ""
        while l < len(s):
            if s[l] == "/":
                curr_num = int(curr_num)
                res.append(s[l+1:l + curr_num + 1])
                
                l += curr_num 
                curr_num = ""
                
            else:
                curr_num += s[l]
            l += 1
        return res
        
