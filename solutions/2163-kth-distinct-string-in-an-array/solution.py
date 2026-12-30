from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq=Counter(arr)
        for s in arr:
            if freq[s]==1:
                k-=1
                if k==0:
                    return s
        return ""
        
        # if k>len(arr):
        #     return ""
        # ans=[]
        # stack=[]
        # for i in arr:
        #     if i not in stack:
        #         ans.append(i)
        #         stack.append(i)
        #     elif i in ans:
        #         ans.remove(i)
        # if len(ans)>=k:
        #     return str(ans[k-1])
        # else:
        #     return ""


