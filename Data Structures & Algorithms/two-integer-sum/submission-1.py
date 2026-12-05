class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        checked = {}
        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in checked:
                return [checked[needed], i]
            else:
                checked[nums[i]] = i


