class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0
        
        for num in num_set:
            bef_num = num - 1

            if bef_num not in num_set:
                #start counting
                length = 1
                next_num = num + 1
                while next_num in num_set:
                    length += 1
                    next_num += 1
                longest = max(length, longest)
        return longest

            