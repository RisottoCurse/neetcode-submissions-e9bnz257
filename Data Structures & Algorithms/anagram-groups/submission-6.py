class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # argument passed is initialised for values data type
        res = defaultdict(list)

        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            key = tuple(count)
            res[key].append(s)
        return list(res.values())

            




        
        