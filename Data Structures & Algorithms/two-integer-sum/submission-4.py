class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # vals = {item: idx for idx, item in enumerate(nums)}

        vals = {}

        for i, num in enumerate(nums):
            vals.setdefault(num, []).append(i)

        for k, v in vals.items():
            diff = target - k
            if diff in vals:
                if diff == k and len(vals[diff]) < 2:
                    print(len(vals[diff]))
                    continue
                return [v[0], vals[diff].pop()]

        