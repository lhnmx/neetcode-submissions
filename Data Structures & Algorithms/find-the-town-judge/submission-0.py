class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        """
        n people
        trust[i] = [a,b]
        meaning a trust b

        find the judge

        judge: trust no one
        everybody trust the judge
        exactly one person satisfy 1 and 2
        """

        trust_dict = {i:False for i in range(1, n+1)}
        trusted = {i:0 for i in range(1, n+1)}

        
        for t in trust:
            a = t[0]
            b = t[1]
            trust_dict[a] = True
            trusted[b] += 1

        res = None
        found = False
        for key, value in trust_dict.items():
            # print(key, value)
            # print(trusted[key])
            if value == False:
                if found:
                    return -1
                if not found:
                    res = key
                    found = True

        if not res:
            return -1
        if trusted[res] == (n-1):
            return res
        else:
            return -1




        


        