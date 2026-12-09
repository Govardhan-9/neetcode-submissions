class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hasNum = {}
        for n in nums:
            if n in hasNum:
                return True
            hasNum[n] = 1
        return False