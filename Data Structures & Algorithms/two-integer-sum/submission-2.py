class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        checked = {}
        for idx, el in enumerate(nums):
            needed = target - el
            if needed in checked:
                return [checked[needed], idx]
            else:
                checked[el] = idx


