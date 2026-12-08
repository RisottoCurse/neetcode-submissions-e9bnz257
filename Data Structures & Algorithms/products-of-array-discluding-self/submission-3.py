class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        res = [1] * len(nums)
        product = 1
        zero_count = 0

        for num in nums:
            if num == 0:
                zero_count += 1
                continue
            product *= num
        
        for i in range(len(nums)):
            if nums[i] == 0 and zero_count == 1:
                res[i] = product
            elif zero_count > 1:
                return [0] * len(nums)
            elif nums[i] != 0 and zero_count == 1:
                res[i] = 0
            else:
                res[i] = product // nums[i]


        return res

            
            

        