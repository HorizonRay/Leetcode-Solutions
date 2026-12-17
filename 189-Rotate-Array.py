from typing import List
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # 核心:将最后k个数字相对位置不变地放到前面
        n=len(nums)
        k%=n # 防止k比n大
        nums[:]=nums[n-k:]+nums[:n-k] # 注意要修改可变数据结构的内容
