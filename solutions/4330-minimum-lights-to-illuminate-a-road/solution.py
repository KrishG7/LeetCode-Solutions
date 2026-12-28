class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n+1)
        for i,v in enumerate(lights):
            if v>0:
                left=max(0,i-v)
                right=min(n-1,i+v)
                diff[left]+=1
                diff[right+1]-=1
        
        added=0
        curr=0
        lit_until=-1
        for i in range(n):
            curr+=diff[i]
            if curr==0 and i>lit_until:
                added+=1
                lit_until=i+2

        return added

        # visible=[False]*n
        # curr=0
        # for i in range(n):
        #     curr+=diff[i]
        #     if curr>0:
        #         visible[i]=True
        
        # added=0
        # i=0
        # while i<n:
        #     if not visible[i]:
        #         added+=1
        #         i+=3
        #     else:
        #         i+=1
        # return added
