class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        sortedCount= sorted(count.items(), 
                    key=lambda item: item[1],
                    reverse = True)
            
        for i in range(k):
            res.append(sortedCount[i][0])

        return res
            

            


        



        