from typing import List
class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        m,n=len(matrix),len(matrix[0])
        ans=[[0]*m for _ in range(n)]
        for i in range(m):
            for j in range(n):
                ans[j][i]=matrix[i][j] # 正好对应ans的空间结构 防止出界 在ans中从上到下 从左到右遍历
        return ans
