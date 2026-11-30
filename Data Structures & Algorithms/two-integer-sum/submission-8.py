class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create a hash map
        map = {}

        for i, num in enumerate(nums):
            # i = key, num = value for nums
            diff = target - num
            if diff in map:
                return [map[diff], i]
            map[num] = i

         






        