class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        inv_nums = {}
        for i, n in enumerate(nums):
            if target - n not in inv_nums:
                inv_nums[target - n] = i
        for i, n in enumerate(nums):
            if n in inv_nums:
                j = inv_nums[n]
                if i != j:
                    if i > j:
                        return [j, i]
                    return [i, j]