class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        a=list(ransomNote)
        b=list(magazine)
        d={}
        for i in range(len(magazine)):
            if magazine[i]not in d:
                d[magazine[i]]=1
            else:
                d[magazine[i]]+=1
        print(d)
        for i in range(len(a)):
            if a[i] not in d:
                return False
            elif d[a[i]]==0:
                return False
            else:
                d[a[i]]-=1

        return True


        