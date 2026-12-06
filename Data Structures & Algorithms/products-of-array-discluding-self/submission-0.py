class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [1] * n
        left = 1
        right = 1
        for i in range(n):
            j = n - 1 - i         
            ans[i] *= left         
            left *= nums[i]        
            ans[j] *= right        
            right *= nums[j]       
        return ans