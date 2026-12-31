class Solution:
    def jump(self, nums: list[int]) -> int:
        # 核心:贪心算法:范围内不管哪个元素能够到达最远距离 只要更新了farthest 就能确保距离一定是最远的 jumps增加的次数就最少
        n=len(nums)
        jumps=farthest=current_end=0 # jumps为最少跳跃次数 farthest为扫描后能够到达的最远距离 current_end为当前能够到达的最远距离
        for i in range(n-1):
            farthest=max(farthest,i+nums[i]) # 更新最远距离
            if i==current_end: # 更新current_end为在原先范围内扫描后的最远距离 确保jumps下一次更新的时候尽可能晚 同时这个时候的更新是为了保证jumps增加最少 即尽可能晚增加
                current_end=farthest
                jumps+=1 # 这次跳跃到current_end刚刚更新的范围内的某个元素上
                if current_end>=n-1: # 所以跳跃后就直接判断是否到达最后一个下标了 因为答案和current_end更新是同时的
                    break
        return jumps
