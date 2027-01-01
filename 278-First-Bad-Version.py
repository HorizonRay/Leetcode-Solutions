# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # 核心:二分算法:通过向中间靠拢找到第一个错误的版本
        left,right=1,n
        while left<right:
            mid=(left+right)//2
            if isBadVersion(mid): # 如果是错误版本 说明平均值在错误版本的一侧 则需要右指针左移
                right=mid
            else: # 如果是在正确版本的范围内 左指针右移
                left=mid+1
        return left
