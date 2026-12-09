class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hasN = {}
        for i,n in enumerate(nums):
            diff = target-n
            if diff in hasN:
                return [hasN[diff], i]
            hasN[n]=i
        