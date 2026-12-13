class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        mp = defaultdict(int)

        for i in range(len(numbers)):
            comp = target - numbers[i]
            if comp in mp:
                return [mp[comp] + 1, i + 1]
            mp[numbers[i]] = i
        return []



        
            
            
            