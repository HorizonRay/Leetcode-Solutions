# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        # 核心:广度优先搜索(BFS) 这样子由浅入深检查每层 一旦遇到叶子节点直接返回
        from collections import deque
        if not root:
            return 0
        dq=deque()
        dq.append(root)
        depth=0
        while dq:
            length=len(dq)
            depth+=1
            for _ in range(length):
                node=dq.popleft()
                if not (node.left or node.right):
                    return depth
                if node.left:
                    dq.append(node.left)
                if node.right:
                    dq.append(node.right)
