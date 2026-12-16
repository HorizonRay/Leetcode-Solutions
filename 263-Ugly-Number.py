class Solution:
    def isUgly(self, n: int) -> bool:
        if n<=0:
            return False
        for p in (2,3,5): # 如果这个数还有其他质因数 那么只对这三个数取余数 结果一定到不了1
            while n%p==0:
                n//=p
        return n==1
