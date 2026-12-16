class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        stack=[]
        mark=set()
        map={c:i for i,c in enumerate(s)}
        for i,char in enumerate(s):
            if char in mark:
                continue
            while stack and stack[-1]>char and map[stack[-1]]>i:
                tran=stack.pop()
                mark.remove(tran)
            stack.append(char)
            mark.add(char)
        result=''.join(stack)
        return result
