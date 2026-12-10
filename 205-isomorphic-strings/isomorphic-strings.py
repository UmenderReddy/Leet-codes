class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d_s={}
        d_t={}
        for i,j in zip(s,t):
            if i in d_s and d_s[i]!=j:
                return False
            if j in d_t and d_t[j]!=i:
                return False
            d_s[i]=j
            d_t[j]=i
        return True