class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        idx = 0
        for i in nums:
            rem_sum = target - i
            if rem_sum in seen:
                return [seen[rem_sum], idx]
            seen[i] = idx
            idx += 1
        return []
