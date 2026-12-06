class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        result = {}
        frequency = [[] for i in range(len(nums) + 1)]

        for n in nums:

            result[n] = 1 + result.get(n, 0)
        
        for n, c in result.items():
            frequency[c].append(n)
        
        res = []
        for i in range(len(frequency) - 1, 0, -1):
            for n in frequency[i]:
                res.append(n)
                if len(res) == k:
                    return res

        
        