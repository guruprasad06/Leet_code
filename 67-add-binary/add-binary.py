class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i=int(a,2)
        j=int(b,2)
        res=i+j
        ans=bin(res)
        return ans[2:]