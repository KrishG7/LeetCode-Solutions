from collections import defaultdict
class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        counts=defaultdict(int)
        ans=0
        for n in nums:
            need=k-n
            if counts[need]>0:
                ans+=1
                counts[need]-=1
            else:
                counts[n]+=1
        return ans

        # nums.sort()
        # left=0
        # right=len(nums)-1
        # ans=0

        # while left<right:
        #     s=nums[left]+nums[right]
        #     if s==k:
        #         ans+=1
        #         left+=1
        #         right-=1
        #     elif s<k:
        #         left+=1
        #     else:
        #         right-=1

        # return ans
        
