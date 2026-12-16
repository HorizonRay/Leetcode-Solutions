from typing import List
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        # 左右前缀和
        n=len(nums)
        prefix_left,prefix_right=[1]*n,[1]*n
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                prefix_left[i]=prefix_left[i-1]+1
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                prefix_right[i]=prefix_right[i+1]+1
        ans=max(prefix_left)
        for i in range(n):
            a=prefix_left[i-1] if i>0 else 0
            b=prefix_right[i+1] if i<n-1 else 0
            if i>0 and i<n-1 and nums[i-1]>nums[i+1]: # 直接替换当前元素 所以+1
                ans=max(ans,a+1,b+1)
            else: # 中间是连续的 或者超出边界 直接a和b和当前元素连接起来
                ans=max(ans,a+b+1)
        return ans
