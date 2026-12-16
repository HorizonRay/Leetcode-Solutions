from typing import List
class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        # 二分查找
        left,right=0,len(arr)-1
        while left<right: # 左右指着相等的时候说明找到
            mid=(left+right)//2
            # 只移动一个指针 防止指针越过
            if arr[mid]<arr[mid+1]:
                left=mid+1
            else:
                right=mid
        return left # 不能用mid+1
