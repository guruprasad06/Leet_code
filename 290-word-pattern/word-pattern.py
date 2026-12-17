class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s=s.split()
        if len(pattern)!=len(s):
            return False
        if len(set(pattern))!=len(set(s)):
            return False
        d={}
        for i in range(len(pattern)):
            if pattern[i] not in d:
                d[pattern[i] ]=s[i]
            else:
                if d[pattern[i]]!=s[i]:
                    return False
        print(d)
        return True