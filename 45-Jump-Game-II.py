class Solution:
    def jump(self, nums: list[int]) -> int:
        # 核心:贪心算法:范围内不管哪个元素能够到达最远距离 只要更新了farthest 就能确保距离一定是最远的 jumps增加的次数就最少
        n=len(nums)
        jumps=farthest=current_end=0 # jumps为最少跳跃次数 farthest为扫描后能够到达的最远距离 current_end为当前能够到达的最远距离
        for i in range(n-1):
            farthest=max(farthest,i+nums[i]) # 更新最远距离
            if i==current_end: # 这个时候才更新是为了保证jumps增加最少 同时更新current_end为在原先范围内扫描后的最远距离 从而确保jumps下一次更新的时候尽可能晚
                jumps+=1
                current_end=farthest
                if current_end>=n-1: # 能够到达
                    break
        return jumps
