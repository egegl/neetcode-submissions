class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        len_nums = len(nums)
        elements = {item: 0 for item in nums}

        for num in nums:
            elements[num] += 1

        # for k,v in elements.items():
        #     print(f"{k}:{v}")
        
        by_value = [v[0] for v in list(sorted(elements.items(), key=lambda item: item[1], reverse=True))]

        return by_value[:k]
