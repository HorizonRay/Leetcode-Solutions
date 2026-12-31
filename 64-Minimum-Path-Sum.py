from typing import List
class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        # 核心:动态规划:从左上方到右下方
        m,n=len(grid),len(grid[0])
        dp=[[0]*n for _ in range(m)] # 开头元素本身有意义 不用创建额外空间
        dp[0][0]=grid[0][0]
        for i in range(1,m): # 先更新边界状态
            dp[i][0]=dp[i-1][0]+grid[i][0]
        for j in range(1,n): # 先更新边界状态
            dp[0][j]=dp[0][j-1]+grid[0][j]
        for i in range(1,m):
            for j in range(1,n):
                dp[i][j]=grid[i][j]+min(dp[i-1][j],dp[i][j-1]) # 从左边或者上边的dp选一个小的
        return dp[m-1][n-1]
