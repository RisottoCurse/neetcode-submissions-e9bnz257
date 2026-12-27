class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if (len(s1)) > len(s2):
            return False

        s1_count = defaultdict(int)
        s2_count = defaultdict(int)

        window_size = len(s1)

        for i in range(len(s1)):
            s1_count[s1[i]] += 1


        for i in range(len(s2) - window_size + 1):
            for j in range(i, i + window_size):
                s2_count[s2[j]] += 1
                if s1_count == s2_count:
                    return True

            s2_count.clear()
        
        return False
            

            



        






        
        