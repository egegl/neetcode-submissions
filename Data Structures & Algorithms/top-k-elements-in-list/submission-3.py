class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        len_nums = len(nums)
        freqs = {}
        buckets = [[] for i in range(len_nums+1)]
        result = []

        for num in nums:
            freqs[num] = freqs.get(num, 0) + 1
        
        for key,val in freqs.items():
            buckets[val].append(key)
        
        for i in range(len_nums, 0, -1):
            for num in buckets[i]:
                result.append(num)
                if len(result) == k:
                    return result