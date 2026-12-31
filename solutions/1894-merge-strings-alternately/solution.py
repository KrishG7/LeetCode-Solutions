class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        out=[]
        for i,j in zip(word1,word2):
            out.append(i)
            out.append(j)
        n=min(len(word1),len(word2))
        out.append(word1[n:])
        out.append(word2[n:])
        return "".join(out)
