class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left = 1
        right = 1
        ans = [1] * n
        for i in range(n):
            j = n-1-i
            ans[i] *= left
            left *= nums[i]
            ans[j] *= right
            right *= nums[j]
        return ans