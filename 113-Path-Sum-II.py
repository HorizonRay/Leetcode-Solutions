# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        # 核心:广度优先搜索(BFS):判断是否是叶子节点和是否等于targetSum
        from collections import deque
        if not root:
            return []
        dq=deque()
        dq.append([root,[root.val]])
        ans=[]
        while dq:
            length=len(dq)
            for _ in range(length):
                node,tran=dq.popleft()
                if not (node.left or node.right) and sum(tran)==targetSum: # 及时判断是否符合条件
                    ans.append(tran)
                if node.left:
                    dq.append([node.left,tran+[node.left.val]]) # 通过列表相加的形式 不会改变tran
                if node.right:
                    dq.append([node.right,tran+[node.right.val]]) # 同上
        return ans
