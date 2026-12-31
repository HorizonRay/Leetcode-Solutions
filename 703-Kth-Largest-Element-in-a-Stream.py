import heapq
from typing import List
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k=k
        self.heap=nums
        heapq.heapify(self.heap)
        while len(self.heap)>k: # 剩下至多k个元素 堆顶元素正好是第k大的元素
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        if len(self.heap)<self.k: # 长度不够直接添加
            heapq.heappush(self.heap,val)
        else: # 长度为k时就替换
            if val>self.heap[0]:
                heapq.heapreplace(self.heap,val) # 先弹出再插入
        return self.heap[0]
