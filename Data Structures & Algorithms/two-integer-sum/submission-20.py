class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # we know the target, and we can iterate along nums and check if the difference is in a List
        # we can use a set for the seen List
        # we also need to track the num:index for returning
        seen = {}
        res = []

        for i, num in enumerate(nums):
            difference = target - num
            if difference in seen:
                return[seen[difference], i]
            else:
                seen[num] = i