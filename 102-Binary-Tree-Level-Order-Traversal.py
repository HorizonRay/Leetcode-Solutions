# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        # 核心:广度优先搜索(BFS)
        from collections import deque
        if not root: # 防止root为空的时候使用val触发'NoneType'报错
            return []
        dq=deque()
        dq.append(root)
        ans=[]
        while dq:
            tran=[]
            length=len(dq)
            for _ in range(length):
                node=dq.popleft()
                tran.append(node.val)
                if node.left:
                    dq.append(node.left)
                if node.right:
                    dq.append(node.right)
            ans.append(tran)
        return ans
