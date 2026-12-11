class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = {}
        for i in range(0, len(nums)):
            if (target - nums[i]) in pairs.keys():
                return sorted([i, pairs[target-nums[i]]])
            pairs[nums[i]] = i