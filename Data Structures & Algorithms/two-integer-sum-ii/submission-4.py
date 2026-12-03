class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # because it is sorted, we can compare backwards to keep comparing the largest number first
        i = 0
        j = len(numbers)
        while j != i:
            if numbers[i] + numbers[j - 1] > target:
                j -= 1
            elif numbers[i] + numbers[j - 1] < target:
                i += 1
            else:
                return[i + 1, j]
                