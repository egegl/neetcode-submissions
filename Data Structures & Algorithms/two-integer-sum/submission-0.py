class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        output = []

        for i in range(len(nums) - 1):
            diff = target - nums[i]
            for j in range(i + 1, len(nums)):
                if nums[j] == diff:
                    output.append(i)
                    output.append(j)
        
        return output

# nums = [3,4,5,6], target = 7
# start from 3 -> 7-3 = 4 -> check if 4 in nums -> if not, move on to next.

