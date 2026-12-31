class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        # 核心:二分查找:向中间靠拢
        left,right=1,len(nums)-1 #前者为最小的数 后者为最大的数
        while left<right:
            mid=(left+right)//2 # 取中间值
            count=sum(1 for num in nums if num<=mid) # 数组里小于等于 mid 的元素个数
            if count>mid: # 如果小于等于mid的元素个数比mid多 说明1到mid的区间中有元素重复 所以右指针左移
                right=mid # 不能移动左指针 防止左指针越过答案
            else: # 如果小于等于mid的元素个数少于等于mid 说明mid+1到n的区间中有元素重复 所以左指针右移
                left=mid+1 # 不能移动右指针 防止右指针越过答案
        return left # 答案一直在左右指针的区间当中
