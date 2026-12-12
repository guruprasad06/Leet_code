class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        
        l=s.split()
        if len(l)!=len(pattern):
            return False
        if len(set(l))!=len(set(pattern)):
            return False
        d={}
        for i in range(len(pattern)):
            if pattern[i] not in d:
                d[pattern[i]]=l[i]
            else:
                if d[pattern[i]]!=l[i]:
                    return False
        return True
     