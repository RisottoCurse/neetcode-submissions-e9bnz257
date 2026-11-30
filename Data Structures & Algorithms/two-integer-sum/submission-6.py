class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        # j = 1

        for i in range(n):
            for j in range(n):
                if target - nums[i] == nums[j] and i != j:
                    return [i, j]





        