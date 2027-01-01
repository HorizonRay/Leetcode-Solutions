from typing import List
class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        # 核心:除了中心节点分别连着其他节点以外 其他节点只和中心节点连在一起
        # 所以只要找到某个元素再次出现 它就是中心节点
        mark=set()
        for node1,node2 in edges:
            if node1 in mark:
                return node1
            if node2 in mark:
                return node2
            mark.add(node1)
            mark.add(node2)
