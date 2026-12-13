class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        mp = defaultdict(int) # key = number, value = index

        for i, num in enumerate(numbers):
            comp = target - num
            if comp in mp: 
                return [mp[comp] + 1, i + 1]
            mp[numbers[i]] = i 
        return []



        
            
            
            