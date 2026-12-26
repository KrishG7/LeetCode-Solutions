class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merged=[]
        n=len(word1)
        m=len(word2)
        for i in range(max(n,m)):
            if i<n:
                merged.append(word1[i])
            if i<m:
                merged.append(word2[i])
        return "".join(merged)
