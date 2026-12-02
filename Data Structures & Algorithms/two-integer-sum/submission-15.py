class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        this_map = {}

        for i, num in enumerate(nums):

            complement = target - num

            if complement in this_map:
                return [this_map[complement], i]
            
            else:
                this_map[num] = i