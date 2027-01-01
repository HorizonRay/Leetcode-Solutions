# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        # 核心:广度优先搜索(BFS)
        from collections import deque
        if not root:
            return 0
        dq=deque()
        depth=0 # 每层循环开始的时候加1 最后直接就是答案
        dq.append(root)
        while dq:
            depth+=1 # 每层循环开始的时候正好加1到达当前层数
            length=len(dq)
            for _ in range(length):
                node=dq.popleft()
                if node.left:
                    dq.append(node.left)
                if node.right:
                    dq.append(node.right)
        return depth
