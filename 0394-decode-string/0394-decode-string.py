class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        for i in s:
            if i!="]":
                stack.append(i)
            else:
                res=""
                while stack[-1]!="[":
                    a=stack.pop()
                    res=a+res
                stack.pop()
                num=""
                while stack and stack[-1].isdigit():
                    num=stack.pop()+num
                stack.append(int(num)*res)
        return "".join(stack)