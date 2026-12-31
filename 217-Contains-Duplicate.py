class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # 当去重后的数组长度和原数组的长度一样的时候返回False
        return len(nums)!=len(set(nums))
