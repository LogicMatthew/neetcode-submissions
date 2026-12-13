from collections import Counter

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_counter = Counter(nums)
        for n, occ in nums_counter.items():
            if occ > 1:
                return True
        return False