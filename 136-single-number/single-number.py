class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        d={}
        print(d)
        for i in nums:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        print(d)
        for i in d:
            if d[i]==1:
                return i