class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # iterate through a sorted nums, and then compare the right side with left and right pointers
        # if sum >0, increment left pointer, if <0 decrement right pointer
        sorted_nums = sorted(nums)
        res = []

        for i, n in enumerate(sorted_nums):
            if i > 0 and n == sorted_nums[i - 1]:
                continue

            l, r = i + 1, len(sorted_nums) - 1
            while l < r:
                three_sum = n + sorted_nums[l] + sorted_nums[r]
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    res.append([n, sorted_nums[l], sorted_nums[r]])
                    # update pointer, check if duplicate
                    l += 1
                    while sorted_nums[l] == sorted_nums[l - 1] and l < r:
                        l += 1
                
        return res