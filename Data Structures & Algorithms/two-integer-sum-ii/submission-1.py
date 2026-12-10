class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            current_sum = numbers[left] + numbers[right]
            if current_sum < target:
                left += 1
                while left < right and numbers[left] == numbers[left - 1]:
                    left += 1
            elif current_sum > target:
                right -= 1
                while left < right and numbers[right] == numbers[right + 1]:
                    right -= 1
            else:
                return [left + 1, right + 1]
        