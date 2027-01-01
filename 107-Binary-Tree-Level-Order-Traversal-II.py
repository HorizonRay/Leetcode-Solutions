# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:
        # 核心:广度优先搜索(BFS):每层从左往右添加 整体从上往下 然后反转答案 
        from collections import deque
        if not root:
            return []
        dq=deque()
        dq.append(root)
        ans=[]
        while dq:
            length=len(dq)
            tran=[] # 答案中的子列表
            for _ in range(length):
                node=dq.popleft()
                tran.append(node.val)
                if node.left:
                    dq.append(node.left)
                if node.right:
                    dq.append(node.right)
            ans.append(tran)
        return list(reversed(ans))
