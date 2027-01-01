# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        # 核心:双端队列(广度优先搜索(BFS))
        from collections import deque
        if not root:
            return []
        dq=deque()
        dq.append(root)
        ans=[]
        judge=0 # 规定偶数从左往右 奇数从右往左
        while dq:
            tran=[]
            length=len(dq)
            for _ in range(length):
                if judge%2==0: # 从左往右
                    node=dq.popleft()
                    tran.append(node.val)
                    if node.left:
                        dq.append(node.left)
                    if node.right:
                        dq.append(node.right)
                else: # 从右往左
                    node=dq.pop()
                    tran.append(node.val)
                    # 此时注意:因为下一层是先弹出左边的元素 所以此时的元素应该先从左往右插入靠右边的元素
                    if node.right:
                        dq.appendleft(node.right)
                    if node.left:
                        dq.appendleft(node.left)
            ans.append(tran)
            judge+=1
        return ans
