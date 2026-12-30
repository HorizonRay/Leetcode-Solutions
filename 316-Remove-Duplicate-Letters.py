class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        # 核心:栈
        stack=[]
        mark=set() # 防止重复
        idx={c:i for i,c in enumerate(s)} # 记录每个元素最后出现的位置 用来判断当前元素在比后面元素大的时候是否能安全弹出 从而尽量使字典序更小
        for i,char in enumerate(s):
            if char in mark: # 栈里那个相同元素没有被弹出 恰恰说明中间没有比它更小的字符 否则那个相同元素早就在while中被弹出了
                continue
            while stack and stack[-1]>char and idx[stack[-1]]>i: # 栈顶元素大于当前元素并且栈顶元素后面的元素中存在和栈顶元素一样的元素 说明这个元素的字典序在当前不是最小的
                tran=stack.pop() # 所以弹出来
                mark.remove(tran) # 并且移除防止误判重复
            stack.append(char) # 没有重复 添加进去
            mark.add(char) # 防止重复
        result=''.join(stack)
        return result
