from typing import List
class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        # 贪心算法经典题
        # 先排序才能让尽可能小的饼干给符合的孩子
        g.sort()
        s.sort()
        ans,judge=0,len(g) # ans既是答案也是索引
        for biscuit in s:
            if ans==judge: # 防止索引越界
                break
            if biscuit>=g[ans]: # 符合条件就向右移动索引
                ans+=1
        return ans
