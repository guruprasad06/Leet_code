class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s=s.split()
        if len(pattern)!=len(s):
            return False
        if len(set(pattern))!=len(set(s)):
            return False
        d={}
        for i in range(len(s)):
            if s[i] not in d:
                d[s[i]]=pattern[i]
            else:
                if d[s[i]]!=pattern[i]:
                    return False
        print(d)
        return True