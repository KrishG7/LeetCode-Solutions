class Solution:
    def reverseVowels(self, s: str) -> str:
        out=list(s)
        low=0
        high=len(s)-1
        vowels=set("aeiouAEIOU")
        while low<high:
            while out[low] not in vowels and low<high:
                low+=1
            while out[high] not in vowels and low<high:
                high-=1
            out[low],out[high]=out[high], out[low]
            low+=1
            high-=1
        return "".join(out)
