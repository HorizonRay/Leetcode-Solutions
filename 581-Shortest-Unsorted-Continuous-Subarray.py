from typing import List
class Solution:
    def findUnsortedSubarray(self, nums: list[int]) -> int:
        # 核心:单调栈
        n=len(nums)
        stack=[]
        left=n # 从右往左判断
        for i in range(n):
            while stack and nums[stack[-1]]>nums[i]: # 出现左边元素大于右边元素的时候说明出现子数组头元素大于尾元素的状态 因此向左移动左指针
                left=min(stack.pop(),left) # 虽然题目要求最短 但是必须确保不会漏 所以使用min函数
            stack.append(i)
        if left==n:
            return 0 # 左指针没变 说明整个子数组升序
        stack.clear() # 清空栈来确定右指针
        right=-1 # 从左往右判断
        for i in range(n-1,-1,-1):
            while stack and nums[stack[-1]]<nums[i]: # 出现左边元素大于右边元素的时候说明出现子数组头元素大于尾元素的状态 因此向右指针向右移动
                right=max(stack.pop(),right) # 虽然题目要求最短 但是必须确保不会漏 所以使用max函数
            stack.append(i)
        return right-left+1 # 返回长度
