class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # we have a target number
        # list is in increasing order

        l = 0
        r = len(numbers) - 1

        while r > l and l != r:
            sum = numbers[l] + numbers[r]
            if sum == target:
                return [l+1,r+1]
            elif sum > target:
                r -= 1
            elif sum < target:
                l += 1
            
            
            