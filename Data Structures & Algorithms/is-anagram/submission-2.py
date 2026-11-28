class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        map1: dict[str, int] = {}
        map2: dict[str, int] = {}

        for c in s:
            map1[c] = map1.get(c, 0) + 1
            # dictionary.get(key, default_value)

        for c in t:
            map2[c] = map2.get(c, 0) + 1

        return map1 == map2

        

        
        



        

        

        