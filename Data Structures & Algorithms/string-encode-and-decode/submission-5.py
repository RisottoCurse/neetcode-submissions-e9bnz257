class Solution:

    def encode(self, strs: List[str]) -> str:
        
        encodedStr = "" 
        
        # iterate over list and add each string with #
        for i in range(len(strs)):

            n = len(strs[i])
            encodedStr += str(n) + "#" + strs[i]

        return encodedStr


    def decode(self, s: str) -> List[str]:

        res = []
        string = ""
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1

            n = int(s[i:j])
            string = s[j + 1 : j + 1 + n]
            res.append(string)
            i = j + 1 + n



        return res
            
