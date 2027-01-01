# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        # 核心:广度优先搜索(BFS)
        from collections import deque
        if not root:
            return 0
        dq=deque()
        dq.append(root)
        ans=1 # 默认根节点是存在的
        while dq:
            length=len(dq)
            for _ in range(length):
                node=dq.popleft()
                if not (node.left or node.right):
                    continue
                if node.left: # 如果左节点存在
                    dq.append(node.left)
                    ans+=1
                if node.right: # 如果右节点存在
                    dq.append(node.right)
                    ans+=1
        return ans
