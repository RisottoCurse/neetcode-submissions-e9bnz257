class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        ord_nums_set = sorted(set(nums)) # gets rid of duplicates and is ordered

        sub_list = []

        res = []

        for i in range(len(ord_nums_set)):
            
            if i == 0:
                sub_list.append(ord_nums_set[i])

            if i > 0:
                if ord_nums_set[i] == sub_list[-1] + 1:
                    sub_list.append(ord_nums_set[i])

                else:
                    res.append(len(sub_list))
                    sub_list.clear()
                    sub_list.append(ord_nums_set[i])

        res.append(len(sub_list))
        return max(res)
            
                
            








        