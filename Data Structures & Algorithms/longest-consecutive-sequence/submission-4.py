class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0

        for num in num_set:  # Loop over num_set (not nums) to skip duplicates
            if (num - 1) not in num_set:
                length = 1
                next_num = num + 1
                while next_num in num_set:
                    length += 1
                    next_num += 1
                longest = max(length, longest)

        return longest

            