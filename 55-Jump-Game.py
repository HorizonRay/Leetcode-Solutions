class Solution:
    def canJump(self, nums: list[int]) -> bool:
        # 贪心算法:能否大于等于最后一个下边
        n=len(nums)
        i,max_i=0,nums[0] # 前者为当前下标 后者为当前能够跳到的最远位置
        while max_i>=i and i<n-1: # 前者确保当前下标是在能够到达的最远距离的范围内 后者防止越界(正好在最后一个下标的时候就可以跳出循环了 因为符合条件)
            max_i=max(max_i,i+nums[i]) # 更新最远距离
            i+=1 # 进入下一个判断
        return max_i>=n-1
