# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        # 核心:广度优先搜索(BFS):每层逐个检查 一旦遇到叶子节点就检查是否符合条件 是就返回True 最终没找到返回False
        from collections import deque
        if not root:
            return False
        dq=deque()
        dq.append([root,root.val])
        while dq:
            length=len(dq)
            for _ in range(length):
                node,value=dq.popleft()
                if not (node.left or node.right) and value==targetSum:
                    return True
                if node.left:
                    dq.append([node.left,node.left.val+value]) # 累加值
                if node.right:
                    dq.append([node.right,node.right.val+value]) # 累加值
        return False
