class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        previousMap = {}  # val -> index
        
        for i, n in enumerate(nums):
            differ = target - n
            if differ in previousMap:
                return [previousMap[differ], i]
            previousMap[n] = i
        return []
