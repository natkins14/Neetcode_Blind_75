class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        result = set(nums)

        longest = 0

        for num in nums:

            if (num - 1) not in result:

                length = 0

                while (num + length) in result:

                    length += 1
                longest = max(length, longest)
                
        return longest

