class Solution:
    def maxScore(self, s: str) -> int:
        from collections import defaultdict,Counter
        # 使用字典模拟哈希表记录左右字符串的字符频率
        freq_left=defaultdict(int)
        freq_right=Counter(s)
        ans,n=0,len(s)
        for i in range(n):
            # 非空子字符串 所以最后一个元素不用判断 第一个元素也不用
            if i==n-1:
                return ans
            freq_left[s[i]]+=1
            freq_right[s[i]]-=1
            ans=max(ans,freq_left['0']+freq_right['1'])
