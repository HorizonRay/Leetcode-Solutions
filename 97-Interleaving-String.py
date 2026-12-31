class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # 核心:动态规划
        m,n,l=len(s1),len(s2),len(s3)
        if m+n!=l: # 长度不相等 无法交错
            return False
        dp=[[False]*(n+1) for _ in range(m+1)] # 创建空间表格:初始化为False 所以之后不需要判断不相等的情况
        dp[0][0]=True
        for i in range(1,m+1): # 边界情况 没有其他选项
            if s1[i-1]==s3[i-1]:
                dp[i][0]=dp[i-1][0]
        for j in range(1,n+1): # 边界情况 没有其他选项
            if s2[j-1]==s3[j-1]:
                dp[0][j]=dp[0][j-1]
        for i in range(1,m+1):
            for j in range(1,n+1):
                k=i+j-1
                if s1[i-1]==s3[k]:
                    dp[i][j]=dp[i][j] or dp[i-1][j] # 只要后两者其中一个是True dp[i][j]就是True
                if s2[j-1]==s3[k]:
                    dp[i][j]=dp[i][j] or dp[i][j-1] # 同上
        return dp[m][n]
