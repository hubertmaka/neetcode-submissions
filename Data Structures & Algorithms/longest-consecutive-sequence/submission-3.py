class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0
        
        for num in nums_set:
            if (num - 1) not in nums_set:
                streak = 0
                while(num + streak) in nums_set:
                    streak += 1
                longest = max(longest, streak)
        
        return longest