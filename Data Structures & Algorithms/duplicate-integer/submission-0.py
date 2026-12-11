class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        x = defaultdict(int)
        for y in nums:
            x[y] += 1
            if x[y] > 1:
                return True
        
        return False
